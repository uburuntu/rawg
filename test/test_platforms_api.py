import rawg
from test.api_case import ApiTestCase


class TestPlatformsApi(ApiTestCase):
    api_class = rawg.PlatformsApi

    async def test_platforms_list(self):
        await self.api.platforms_list(page=2, _preload_content=False)
        self.assert_get('/platforms', page='2')

    async def test_platforms_lists_parents_list(self):
        await self.api.platforms_lists_parents_list(page=2, _preload_content=False)
        self.assert_get('/platforms/lists/parents', page='2')

    async def test_platforms_read(self):
        await self.api.platforms_read(id=42, _preload_content=False)
        self.assert_get('/platforms/42')
