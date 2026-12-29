"""Offline contract tests for session ownership and aiohttp request options."""

import asyncio
import unittest
from unittest.mock import AsyncMock, patch

import aiohttp

import rawg
from test.api_case import ApiTestCase


class TestSessionLifecycle(unittest.TestCase):
    def test_client_created_before_event_loop_reuses_and_closes_session(self):
        client = rawg.ApiClient(rawg.Configuration(api_key={'key': 'fixture'}))

        async def run():
            async with client:
                session = client.rest_client.pool_manager
                self.assertIs(session, client.rest_client.pool_manager)
                self.assertFalse(session.closed)
                session.request = AsyncMock()
                await rawg.GamesApi(client).games_list(_preload_content=False)
                session.request.assert_awaited_once()
            self.assertTrue(session.closed)
            await client.close()
            with self.assertRaisesRegex(RuntimeError, 'closed'):
                await rawg.GamesApi(client).games_list(_preload_content=False)
            session.request.assert_awaited_once()

        asyncio.run(run())

    def test_unused_client_does_not_allocate_session(self):
        with patch('rawg.rest.aiohttp.ClientSession') as session:
            client = rawg.ApiClient()
            asyncio.run(client.close())
            session.assert_not_called()


class TestTransport(ApiTestCase):
    api_class = rawg.GamesApi

    async def test_timeout_pair_reaches_aiohttp_as_connect_and_read_limits(self):
        self.respond_with({'count': 0, 'results': []})
        await self.api.games_list(_request_timeout=(2, 7.5))
        timeout = self.request.await_args.kwargs['timeout']
        self.assertIsInstance(timeout, aiohttp.ClientTimeout)
        self.assertEqual(timeout.connect, 2)
        self.assertEqual(timeout.sock_read, 7.5)
        self.assertIsNone(timeout.total)

    async def test_default_scalar_and_explicit_aiohttp_timeout(self):
        self.respond_with({'count': 0, 'results': []})
        explicit = aiohttp.ClientTimeout(total=25)
        for value, expected in ((None, 300), (0, 0), (3.5, 3.5), (explicit, explicit)):
            with self.subTest(value=value):
                await self.api.games_list(_request_timeout=value)
                self.assertEqual(self.request.await_args.kwargs['timeout'], expected)

    async def test_malformed_timeout_fails_before_request(self):
        for value in ((1,), ('bad', 2), (1, 2, 3)):
            with self.subTest(value=value):
                with self.assertRaises(rawg.ApiValueError):
                    await self.api.games_list(_request_timeout=value)
        self.request.assert_not_awaited()

    async def test_request_does_not_mutate_callers_headers(self):
        headers = {'content-type': 'application/example'}
        await self.api.api_client.rest_client.GET(
            'https://example.invalid', headers=headers, _preload_content=False,
        )
        self.assertEqual(headers, {'content-type': 'application/example'})
        self.assertEqual(self.request.await_args.kwargs['headers']['Content-Type'],
                         'application/example')

    async def test_cancellation_closes_session_on_context_exit(self):
        self.respond_with({})
        self.request.return_value.read.side_effect = asyncio.CancelledError()
        client = self.api.api_client
        session = client.rest_client.pool_manager
        with self.assertRaises(asyncio.CancelledError):
            async with client:
                await self.api.games_list()
        self.assertTrue(session.closed)
