import rawg
from test.api_case import ApiTestCase


class TestGamesApi(ApiTestCase):
    api_class = rawg.GamesApi

    async def test_games_achievements_read(self):
        await self.api.games_achievements_read(id=42, _preload_content=False)
        self.assert_get('/games/42/achievements')

    async def test_games_additions_list(self):
        await self.api.games_additions_list(game_pk=42, _preload_content=False)
        self.assert_get('/games/42/additions')

    async def test_games_development_team_list(self):
        await self.api.games_development_team_list(game_pk=42, _preload_content=False)
        self.assert_get('/games/42/development-team')

    async def test_games_game_series_list(self):
        await self.api.games_game_series_list(game_pk=42, _preload_content=False)
        self.assert_get('/games/42/game-series')

    async def test_games_list(self):
        self.respond_with({'count': 1, 'results': [
            {'id': 42, 'slug': 'cocoon-2', 'name': 'COCOON', 'rating': 4.0},
        ]})
        page = await self.api.games_list(search='COCOON')
        self.assert_get('/games', search='COCOON')
        self.assertEqual(page.results[0].slug, 'cocoon-2')
        self.assertEqual(page.results[0].id, 42)

    async def test_empty_search(self):
        self.respond_with({'count': 0, 'results': []})
        page = await self.api.games_list(search='Unknown game')
        self.assert_get('/games', search='Unknown game')
        self.assertEqual(page.results, [])

    async def test_games_movies_read(self):
        await self.api.games_movies_read(id=42, _preload_content=False)
        self.assert_get('/games/42/movies')

    async def test_games_parent_games_list(self):
        await self.api.games_parent_games_list(game_pk=42, _preload_content=False)
        self.assert_get('/games/42/parent-games')

    async def test_games_read(self):
        self.respond_with({'id': 42, 'name': 'COCOON', 'rating': 4.0})
        game = await self.api.games_read(id='cocoon-2')
        self.assert_get('/games/cocoon-2')
        self.assertEqual(game.name, 'COCOON')

    async def test_games_read_by_id(self):
        await self.api.games_read(id=42, _preload_content=False)
        self.assert_get('/games/42')

    async def test_games_reddit_read(self):
        await self.api.games_reddit_read(id=42, _preload_content=False)
        self.assert_get('/games/42/reddit')

    async def test_games_screenshots_list(self):
        await self.api.games_screenshots_list(game_pk=42, _preload_content=False)
        self.assert_get('/games/42/screenshots')

    async def test_games_stores_list(self):
        await self.api.games_stores_list(game_pk=42, _preload_content=False)
        self.assert_get('/games/42/stores')

    async def test_games_suggested_read(self):
        await self.api.games_suggested_read(id=42, _preload_content=False)
        self.assert_get('/games/42/suggested')

    async def test_games_twitch_read(self):
        await self.api.games_twitch_read(id=42, _preload_content=False)
        self.assert_get('/games/42/twitch')

    async def test_games_youtube_read(self):
        await self.api.games_youtube_read(id=42, _preload_content=False)
        self.assert_get('/games/42/youtube')
