"""Exercise RAWG credential handling with a mocked aiohttp transport."""

import asyncio
import json
from urllib.parse import parse_qsl, quote_plus, urlsplit
from unittest.mock import AsyncMock

import aiohttp
from multidict import CIMultiDict

import rawg
from test.api_case import ApiTestCase


class TestApiCredentials(ApiTestCase):
    api_class = rawg.GamesApi
    key = 'fixture+key /for-tests'

    async def asyncSetUp(self):
        await super().asyncSetUp()
        self.client = self.api.api_client
        self.client.configuration.api_key = {'key': self.key}
        self.encoded_key = quote_plus(self.key)
        self.normalized_key = self.encoded_key.replace('%2F', '/')

    def assert_private(self, *values):
        for value in values:
            self.assertNotIn(self.key, str(value))
            self.assertNotIn(self.encoded_key, str(value))
            self.assertNotIn(self.normalized_key, str(value))

    async def test_pagination_links_and_preloaded_data(self):
        link = ('https://example.invalid/games?key=' + self.encoded_key +
                '&page=2&search=A%20B&tags=one&tags=two&blank=&KEY=another#results')
        clean = 'https://example.invalid/games?page=2&search=A%20B&tags=one&tags=two&blank=#results'
        self.respond_with({'count': 2, 'next': link, 'previous': '/games?%6Bey=another',
                           'results': [{'id': 1, 'name': 'A & B', 'rating': 2}]})
        self.request.return_value.headers = CIMultiDict([
            ('Location', link), ('X-Example', '1'), ('X-Example', '2'),
        ])
        with self.assertLogs('rawg.rest', level='DEBUG') as logs:
            page, status, headers = await self.api.games_list_with_http_info(search='A B')
        params = parse_qsl(urlsplit(self.request.await_args.kwargs['url']).query)
        self.assertCountEqual(params, [('search', 'A B'), ('key', self.key)])
        self.assertEqual(status, 200)
        self.assertEqual(page.next, clean)
        self.assertEqual(page.previous, '/games')
        self.assertEqual(headers.getall('x-example'), ['1', '2'])
        self.assertEqual(headers['location'], clean)
        self.assertEqual(self.client.last_response.getheader('LOCATION'), clean)
        self.assertEqual(json.loads(self.client.last_response.data)['next'], clean)
        self.assert_private(repr(page), page.to_dict(), self.client.last_response.data,
                            headers, logs.output)
        self.assertNotIn('A & B', str(logs.output))

    async def test_unrelated_data_is_unchanged(self):
        payload = {'count': 0, 'results': [], 'next': None, 'previous': '/games?monkey=1'}
        self.respond_with(payload)
        page = await self.api.games_list()
        self.assertIsNone(page.next)
        self.assertEqual(page.previous, payload['previous'])
        self.assertEqual(self.client.last_response.data, json.dumps(payload))

    async def test_http_error_with_non_utf8_body_and_echoed_key(self):
        self.respond_with({})
        response = self.request.return_value
        response.status = 502
        response.reason = 'Gateway error ' + self.key
        response.headers = {'Location': '/games?page=3&key=' + self.encoded_key,
                            'X-Error': self.key}
        response.read = AsyncMock(return_value=b'\xff retry ' + self.encoded_key.encode())
        with self.assertLogs('rawg.rest', level='DEBUG') as logs:
            with self.assertRaises(rawg.ApiException) as raised:
                await self.api.games_read(id=1)
        error = raised.exception
        self.assertEqual(error.status, 502)
        self.assertIn('retry', error.body)
        self.assertEqual(error.headers['location'], '/games?page=3')
        self.assert_private(error, error.headers, error.body, error.reason, logs.output)

    async def test_credential_bearing_transport_exception(self):
        self.request.side_effect = aiohttp.InvalidURL('/games?key=' + self.encoded_key)
        with self.assertRaises(rawg.ApiException) as raised:
            await self.api.games_read(id=1)
        self.assert_private(raised.exception, repr(raised.exception))

    async def test_credentials_in_normalized_timeout_url_are_private_even_in_raw_mode(self):
        url = 'https://example.invalid/games?page=2&key=' + self.normalized_key
        self.request.side_effect = asyncio.TimeoutError('Timed out accessing ' + url)
        with self.assertRaises(rawg.ApiException) as raised:
            await self.api.games_list(_preload_content=False)
        self.assert_private(raised.exception, repr(raised.exception))

    async def test_redirect_is_not_followed_or_exposed_with_credentials(self):
        self.respond_with({})
        response = self.request.return_value
        response.status = 302
        response.headers = {'Location': 'http://other.invalid/?key=' + self.encoded_key + '&page=2'}
        with self.assertRaises(rawg.ApiException) as raised:
            await self.api.games_list()
        self.request.assert_awaited_once()
        self.assertFalse(self.request.await_args.kwargs['allow_redirects'])
        self.assertEqual(raised.exception.status, 302)
        self.assertEqual(raised.exception.headers['location'], 'http://other.invalid/?page=2')
        self.assert_private(raised.exception)

    async def test_echoed_url_in_success_data_and_headers(self):
        url = 'https://example.invalid/games?key=' + self.normalized_key + '&page=3'
        other = 'https://other.invalid/?key=unrelated'
        self.respond_with({'count': 0, 'results': [], 'echo': url, 'other': other})
        self.request.return_value.headers = {'X-Request-URL': url}
        await self.api.games_list()
        response = self.client.last_response
        self.assert_private(response.data, response.headers)
        payload = json.loads(response.data)
        self.assertIn('&page=3', payload['echo'])
        self.assertEqual(payload['other'], other)

    async def test_json_error_preserves_structure_but_redacts_key_echoes(self):
        self.respond_with({'detail': ['Invalid key ' + self.key],
                           'url': '/games?key=' + self.encoded_key})
        self.request.return_value.status = 403
        with self.assertRaises(rawg.ApiException) as raised:
            await self.api.games_list()
        error = raised.exception
        self.assertEqual(error.status, 403)
        self.assertIn('Invalid key', json.loads(error.body)['detail'][0])
        self.assert_private(error, error.body)

    async def test_transport_errors_without_credentials_are_unchanged(self):
        self.request.side_effect = aiohttp.ClientConnectionError('connection lost')
        with self.assertRaisesRegex(aiohttp.ClientConnectionError, 'connection lost'):
            await self.api.games_list()

    async def test_missing_or_blank_keys_do_not_send_requests(self):
        for config in ({}, {'key': ''}, {'key': None}, {'key': ' \t\n'}):
            with self.subTest(config=config):
                self.client.configuration.api_key = config
                with self.assertRaisesRegex(rawg.ApiException, 'API key'):
                    await self.api.games_list()
        self.request.assert_not_awaited()

    async def test_raw_response_remains_caller_owned(self):
        self.respond_with({'next': '/games?key=' + self.encoded_key})
        response = await self.api.games_list(_preload_content=False)
        self.assertIs(response, self.request.return_value)
        response.read.assert_not_awaited()
