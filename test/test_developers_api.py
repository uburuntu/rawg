import rawg
from test.api_case import ApiTestCase


class TestDevelopersApi(ApiTestCase):
    api_class = rawg.DevelopersApi

    async def test_developers_list(self):
        await self.api.developers_list(page=2, _preload_content=False)
        self.assert_get('/developers', page='2')

    async def test_developers_read(self):
        await self.api.developers_read(id=42, _preload_content=False)
        self.assert_get('/developers/42')
