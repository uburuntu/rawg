import rawg
from test.api_case import ApiTestCase


class TestGenresApi(ApiTestCase):
    api_class = rawg.GenresApi

    async def test_genres_list(self):
        await self.api.genres_list(page=2, _preload_content=False)
        self.assert_get('/genres', page='2')

    async def test_genres_read(self):
        await self.api.genres_read(id=42, _preload_content=False)
        self.assert_get('/genres/42')
