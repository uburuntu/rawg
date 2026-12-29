import rawg
from test.api_case import ApiTestCase


class TestCreatorsApi(ApiTestCase):
    api_class = rawg.CreatorsApi

    async def test_creators_list(self):
        await self.api.creators_list(page=2, _preload_content=False)
        self.assert_get('/creators', page='2')

    async def test_creators_read(self):
        await self.api.creators_read(id=42, _preload_content=False)
        self.assert_get('/creators/42')
