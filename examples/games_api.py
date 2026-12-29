import asyncio
import os

import rawg


async def show_games(slugs):
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as api_client:
        api = rawg.GamesApi(api_client)
        coros = [api.games_read(id=slug) for slug in slugs]
        for coro in asyncio.as_completed(coros):
            game: rawg.GameSingle = await coro
            print('——————————————————————————————————————————————')
            print('        Name |', game.name)
            print('    Released |', game.released)
            print('      Rating |', game.rating)
            print('Achievements |', game.achievements_count)
            print('     Website |', game.website)
            print('  Metacritic |', game.metacritic)
            print('——————————————————————————————————————————————')
            print()


if __name__ == '__main__':
    asyncio.run(show_games(['grand-theft-auto-v', 'minecraft']))
