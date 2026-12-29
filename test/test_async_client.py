"""Convenience API tests using the real request builder and model decoder."""

import os
import unittest
from unittest.mock import AsyncMock, patch
from urllib.parse import parse_qs, urlsplit

import rawg
from test.api_case import ApiTestCase


class TestConfiguration(unittest.TestCase):
    def test_key_validation_and_precedence(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(rawg.ApiKeyError):
                rawg.AsyncClient()
        with patch.dict(os.environ, {'RAWG_API_KEY': ' env-key '}):
            self.assertEqual(rawg.AsyncClient().configuration.api_key['key'], 'env-key')
            self.assertEqual(rawg.AsyncClient(' own ').configuration.api_key['key'], 'own')
            with self.assertRaises(rawg.ApiKeyError):
                rawg.AsyncClient('   ')

    def test_invalid_timeout(self):
        for value in [0, -1, True, '30', float('inf'), float('nan')]:
            with self.subTest(value=value), self.assertRaises(rawg.ApiValueError):
                rawg.AsyncClient('test-key', timeout=value)

    def test_existing_basic_token(self):
        config = rawg.Configuration(username='user', password='pass')
        self.assertEqual(config.get_basic_auth_token(), 'Basic dXNlcjpwYXNz')


class TestAsyncClient(ApiTestCase):
    async def asyncSetUp(self):
        self.client = rawg.AsyncClient('test-key', timeout=8.5)
        self.addAsyncCleanup(self.client.close)
        self.request = AsyncMock()
        self.client.rest_client.pool_manager.request = self.request

    async def test_group_session_and_timeout(self):
        for name in ('games', 'genres', 'tags', 'developers', 'publishers', 'platforms',
                     'creators', 'creator_roles', 'stores'):
            self.assertIs(getattr(self.client, name).api_client, self.client)
        self.respond_with({'count': 0, 'results': []})
        await self.client.developers.developers_list(search='Studio', _request_timeout=5)
        self.assert_get('/developers', search='Studio')
        self.assertEqual(self.request.await_args.kwargs['timeout'], 5)

    async def test_search_title_and_filters(self):
        self.respond_with({'count': 1, 'results': [{'id': 8, 'name': 'COCOON'}]})
        page = await self.client.search(' COCOON ', page=2, page_size=5,
                                        genres=['adventure', 'puzzle'], platforms=(4, 6))
        self.assert_get('/games', page='2', page_size='5', search='COCOON',
                        genres='adventure,puzzle', platforms='4,6')
        self.assertIsInstance(page.results[0], rawg.Game)
        self.assertEqual(self.request.await_args.kwargs['timeout'], 8.5)

    async def test_fetch_by_id_or_slug(self):
        for value in [42, 'example-2']:
            self.request.reset_mock()
            self.respond_with({'id': 42, 'slug': 'example-2'})
            game = await self.client.game(value)
            self.assert_get('/games/' + str(value))
            self.assertIsInstance(game, rawg.GameSingle)
            self.assertEqual(game.id, 42)

    async def test_invalid_parameters_fail_locally(self):
        for bad_id in [0, -1, None, True, '', ' ', '..', 1.2]:
            with self.subTest(bad_id=bad_id), self.assertRaises(rawg.ApiValueError):
                await self.client.game(bad_id)
        for args in [{'page': 0}, {'page_size': -2}, {'async_req': True}, {'_headers': {}}]:
            with self.assertRaises(rawg.ApiValueError):
                await self.client.search('A game', **args)
        with self.assertRaises(rawg.ApiValueError):
            await self.client.search('  ')
        for args in [{'limit': -1}, {'limit': None}, {'page_size': 0}, {'search': ''}]:
            with self.assertRaises(rawg.ApiValueError):
                await self.client.iter_games(**args).__anext__()
        self.request.assert_not_awaited()

    async def test_bounded_iteration_and_untrusted_next_link(self):
        responses = []
        for start in (1, 3):
            self.respond_with({'results': [{'id': start}, {'id': start + 1}], 'count': 9,
                               'next': 'https://example.invalid/other?page=9'})
            responses.append(self.request.return_value)
        self.request.side_effect = responses
        games = self.client.iter_games('Co-op', limit=3, page_size=2, ordering='-rating')
        self.request.assert_not_awaited()
        self.assertEqual([game.id async for game in games], [1, 2, 3])
        self.assertEqual(self.request.await_count, 2)
        for n, call in enumerate(self.request.await_args_list, 1):
            url = urlsplit(call.kwargs['url'])
            self.assertEqual(url.netloc, 'api.rawg.io')
            self.assertEqual(parse_qs(url.query), {
                'page': [str(n)], 'page_size': ['2'], 'key': ['test-key'],
                'ordering': ['-rating'], 'search': ['Co-op'],
            })

    async def test_no_unnecessary_page_requests(self):
        self.assertEqual([g async for g in self.client.iter_games(limit=0)], [])
        self.request.assert_not_awaited()
        for data in [{'count': 1, 'results': [{'id': 1}], 'next': None},
                     {'count': 0, 'results': [], 'next': '?page=2'}]:
            self.request.reset_mock()
            self.respond_with(data)
            items = [g async for g in self.client.iter_games(limit=4)]
            self.assertEqual(len(items), data['count'])
            self.assert_get('/games', page='1', page_size='4')

    async def test_malformed_responses(self):
        for data in [None, [], {'results': 'no'}, {'detail': 'missing'}]:
            self.respond_with(data)
            with self.assertRaises(rawg.ApiValueError):
                await self.client.search('A game')
        self.respond_with({})
        self.request.return_value.read.return_value = b'<html>'
        with self.assertRaisesRegex(rawg.ApiValueError, 'JSON'):
            await self.client.game(1)
        self.request.return_value.headers['content-type'] = 'application/json; charset=bogus'
        with self.assertRaisesRegex(rawg.ApiValueError, 'decode'):
            await self.client.game(1)
