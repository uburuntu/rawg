import rawg
from test.api_case import ApiTestCase


class TestTagsApi(ApiTestCase):
    api_class = rawg.TagsApi

    async def test_tags_list(self):
        await self.api.tags_list(page=2, _preload_content=False)
        self.assert_get('/tags', page='2')

    async def test_tags_read(self):
        await self.api.tags_read(id=42, _preload_content=False)
        self.assert_get('/tags/42')
