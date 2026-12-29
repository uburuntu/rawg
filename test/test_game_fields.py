"""Game metadata returned by RAWG but omitted from the public Swagger document."""

import rawg
from test.api_case import ApiTestCase


class TestGameFields(ApiTestCase):
    api_class = rawg.GamesApi

    def metadata(self):
        return {
            'id': 42, 'rating': 4.5,
            'genres': [{'id': 3, 'name': 'Adventure', 'future': 7}],
            'tags': [{'id': 8, 'name': 'Co-op', 'language': 'eng'}],
            'stores': [{
                'store': {'id': 2, 'name': 'Example store', 'slug': 'example-store',
                          'region': 'world'},
                'extra': True,
            }],
            'parent_platforms': [{'platform': {'id': 1, 'name': 'PC'}}],
            'reviews_count': 35,
            'future_field': {'id': 4},
        }

    def assert_metadata(self, game):
        self.assertIsInstance(game.genres[0], rawg.Genre)
        self.assertEqual(game.genres[0].name, 'Adventure')
        self.assertIsInstance(game.tags[0], rawg.Tag)
        self.assertEqual(game.tags[0].language, 'eng')
        self.assertIsInstance(game.stores[0], rawg.GameStore)
        self.assertIsInstance(game.stores[0].store, rawg.Store)
        self.assertEqual(game.stores[0].store.slug, 'example-store')
        self.assertIsInstance(game.parent_platforms[0], rawg.GamePlatformsInner)
        self.assertEqual(game.parent_platforms[0].platform.name, 'PC')
        self.assertEqual(game.reviews_count, 35)
        self.assertEqual(game.additional_properties, {'future_field': {'id': 4}})
        self.assertEqual(game.genres[0].additional_properties, {'future': 7})
        self.assertEqual(game.stores[0].additional_properties, {'extra': True})
        self.assertEqual(game.stores[0].store.additional_properties, {'region': 'world'})
        data = game.to_dict(serialize=True)
        self.assertNotIn('future_field', data)
        self.assertEqual(data['stores'][0]['store']['id'], 2)
        self.assertNotIn('region', data['stores'][0]['store'])

    async def test_list_metadata_and_screenshot_previews(self):
        data = self.metadata()
        data['short_screenshots'] = [{'id': 5, 'image': 'https://example.org/shot.png'}]
        self.respond_with({'count': 1, 'results': [data]})
        page = await self.api.games_list()
        game = page.results[0]
        self.assert_metadata(game)
        self.assertIsNone(game.stores[0].id)
        self.assertIsNone(game.stores[0].url)
        self.assertIsInstance(game.short_screenshots[0], rawg.ScreenShot)
        self.assertEqual(page.to_dict()['results'][0]['short_screenshots'][0]['id'], 5)

    async def test_details_and_credits(self):
        data = self.metadata()
        data['stores'][0].update(id=19, url='https://store.example/game')
        data['stores'][0]['store'].update(domain='store.example', games_count=5)
        self.respond_with({
            **data,
            'developers': [{'id': 17, 'name': 'Studio'}],
            'publishers': [{'id': 29, 'name': 'Publisher'}],
            'description': '<p>Text</p>',
            'description_raw': 'Text',
        })
        game = await self.api.games_read(id=42)
        self.assert_metadata(game)
        self.assertEqual(game.stores[0].id, 19)
        self.assertEqual(game.stores[0].store.domain, 'store.example')
        self.assertEqual(game.to_dict()['stores'][0]['url'], 'https://store.example/game')
        self.assertIsInstance(game.developers[0], rawg.Developer)
        self.assertIsInstance(game.publishers[0], rawg.Publisher)
        self.assertEqual(game.description, '<p>Text</p>')
        self.assertEqual(game.description_raw, 'Text')
        self.assertEqual(game.to_dict()['developers'][0]['name'], 'Studio')
        serialized = self.api.api_client.sanitize_for_serialization(game)
        self.assertEqual(serialized['publishers'], [{'id': 29, 'name': 'Publisher'}])
        self.assertEqual(serialized['description_raw'], 'Text')

    async def test_optional_fields_distinguish_empty_lists_from_missing_values(self):
        self.respond_with({'id': 42, 'tags': [], 'stores': None, 'description_raw': ''})
        game = await self.api.games_read(id=42)
        self.assertEqual(game.tags, [])
        self.assertIsNone(game.stores)
        self.assertIsNone(game.genres)
        self.assertIsNone(game.developers)
        self.assertEqual(game.description_raw, '')

    def test_original_positional_configuration(self):
        config = rawg.Configuration()
        for cls, position in ((rawg.Game, 19), (rawg.GameSingle, 42)):
            with self.subTest(model=cls.__name__):
                game = cls(*([None] * position), config, genres=[rawg.Genre(name='Puzzle')])
                self.assertIs(game.local_vars_configuration, config)
                self.assertEqual(game.genres[0].name, 'Puzzle')
