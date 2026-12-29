"""Regressions from the live API. All examples use synthetic data."""

import rawg
from test.api_case import ApiTestCase


class TestGamePages(ApiTestCase):
    api_class = rawg.GamesApi
    cases = (
        ('achievements', rawg.GamesAchievementsList200Response, rawg.ParentAchievement),
        ('movies', rawg.GamesMoviesList200Response, rawg.Movie),
        ('reddit', rawg.GamesRedditList200Response, rawg.Reddit),
    )

    async def test_typed_pages(self):
        for route, page_type, item_type in self.cases:
            with self.subTest(route=route):
                self.request.reset_mock()
                self.respond_with({
                    'count': 12, 'previous': '?page=1', 'next': '?page=3&key=test-key',
                    'results': [{'id': 4, 'name': 'example'}, {'id': 5}],
                })
                read = getattr(self.api, 'games_' + route + '_read_with_http_info')
                page, status, _ = await read(id='example', page=2, page_size=2)
                self.assert_get('/games/example/' + route, page='2', page_size='2')
                self.assertEqual(status, 200)
                self.assertIsInstance(page, page_type)
                self.assertEqual((page.count, page.next, page.previous), (12, '?page=3', '?page=1'))
                self.assertIsInstance(page.results[0], item_type)
                self.assertEqual([obj.id for obj in page.results], [4, 5])
                self.assertEqual(page.to_dict(serialize=True)['results'][0]['name'], 'example')
                self.assertNotIn('test-key', repr(page))

    async def test_empty_page(self):
        for route, page_type, _ in self.cases:
            with self.subTest(route=route):
                self.respond_with({'count': 0, 'results': [], 'next': None, 'previous': None})
                read = getattr(self.api, 'games_' + route + '_read')
                page = await read(id=1)
                self.assertIsInstance(page, page_type)
                self.assertEqual(page.results, [])
                self.assertEqual(page.count, 0)

    async def test_single_item_responses_are_preserved(self):
        for route, _, item_type in self.cases:
            with self.subTest(route=route):
                self.respond_with({'id': 3, 'name': 'single'})
                read = getattr(self.api, 'games_' + route + '_read')
                item = await read(id=1)
                self.assertIsInstance(item, item_type)
                self.assertEqual(item.name, 'single')

    async def test_invalid_responses_do_not_become_empty_models(self):
        for bad in ({'detail': 'unexpected'}, {'count': 5, 'results': None}, {'results': []}):
            self.respond_with(bad)
            with self.assertRaises(rawg.ApiValueError):
                await self.api.games_achievements_read(id=1)

    async def test_unknown_fields_stay_separate_from_methods_and_declared_properties(self):
        extra = {'future_summary': 'text', 'to_dict': 'collision', 'future_genres': [{'id': 1}]}
        self.respond_with({'id': 42, 'name': 'title', **extra})
        game = await self.api.games_read(id=42)
        self.assertEqual(game.additional_properties, extra)
        self.assertEqual(game.to_dict()['name'], 'title')
        self.assertNotIn('future_summary', game.to_dict())
        self.respond_with({'count': 1, 'results': [{'id': 42, 'future_tags': [{'id': 2}]}]})
        page = await self.api.games_list()
        self.assertEqual(page.results[0].additional_properties['future_tags'], [{'id': 2}])
