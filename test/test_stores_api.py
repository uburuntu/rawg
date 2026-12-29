import rawg
from test.api_case import ApiTestCase


class TestStoresApi(ApiTestCase):
    api_class = rawg.StoresApi

    async def test_stores_list(self):
        await self.api.stores_list(page=2, _preload_content=False)
        self.assert_get('/stores', page='2')

    async def test_stores_read(self):
        await self.api.stores_read(id=42, _preload_content=False)
        self.assert_get('/stores/42')
