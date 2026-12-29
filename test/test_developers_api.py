import rawg
from test.api_case import ApiTestCase


class TestDevelopersApi(ApiTestCase):
    api_class = rawg.DevelopersApi

    async def test_developers_list(self):
        await self.api.developers_list(page=2, _preload_content=False)
        self.assert_get('/developers', page='2')

    async def test_search_with_pagination(self):
        name = 'Étoile & Co+'
        self.respond_with({'count': 1, 'results': [{'id': 42, 'name': name}]})
        page = await self.api.developers_list(search=name, page=1, page_size=5)
        self.assert_get('/developers', search=name, page='1', page_size='5')
        self.assertEqual(page.results[0].name, name)
        self.assertEqual(page.results[0].id, 42)

    async def test_none_search_is_omitted(self):
        self.respond_with({'count': 0, 'results': []})
        page, status, _ = await self.api.developers_list_with_http_info(search=None)
        self.assert_get('/developers')
        self.assertEqual(status, 200)
        self.assertEqual(page.results, [])

    async def test_search_is_only_available_on_the_list(self):
        with self.assertRaises(rawg.ApiTypeError):
            await self.api.developers_read(id=42, search='Annapurna Interactive')
        self.request.assert_not_awaited()

    async def test_developers_read(self):
        await self.api.developers_read(id=42, _preload_content=False)
        self.assert_get('/developers/42')
