"""Exercise the real async client without sending requests to RAWG."""

import json
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock
from urllib.parse import parse_qsl, urlsplit

import rawg


class ApiTestCase(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        config = rawg.Configuration(api_key={'key': 'test-key'})
        client = rawg.ApiClient(config)
        self.addAsyncCleanup(client.close)
        self.request = AsyncMock()
        client.rest_client.pool_manager.request = self.request
        self.api = self.api_class(client)

    def respond_with(self, data):
        self.request.return_value = SimpleNamespace(
            status=200, reason='OK', headers={'content-type': 'application/json'},
            read=AsyncMock(return_value=json.dumps(data).encode()),
        )

    def assert_get(self, path, **query):
        self.request.assert_awaited_once()
        args = self.request.await_args.kwargs
        self.assertEqual(args['method'], 'GET')
        url = urlsplit(args['url'])
        self.assertEqual(url.path, '/api' + path)
        self.assertCountEqual(parse_qsl(url.query), [('key', 'test-key'), *query.items()])
