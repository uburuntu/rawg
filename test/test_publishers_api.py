import rawg
from test.api_case import ApiTestCase


class TestPublishersApi(ApiTestCase):
    api_class = rawg.PublishersApi

    async def test_publishers_list(self):
        await self.api.publishers_list(page=2, _preload_content=False)
        self.assert_get('/publishers', page='2')

    async def test_publishers_read(self):
        await self.api.publishers_read(id=42, _preload_content=False)
        self.assert_get('/publishers/42')
