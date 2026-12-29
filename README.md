# rawg

[![PyPI](https://img.shields.io/pypi/v/rawg.svg)](https://pypi.org/project/rawg/)

An async Python client for the [RAWG video games database](https://rawg.io/).
Search for games by title, look up details and explore the
[API endpoints](#documentation-for-api-endpoints).

## Getting started

Install the client and get a [RAWG API key](https://rawg.io/apidocs).
Set the `RAWG_API_KEY` environment variable before running the examples.
They use `asyncio.run`, available in Python 3.7 and later.

```sh
python -m pip install rawg
```

### Find a game by title

A display title like `COCOON` can return a 404 when passed directly to
`games_read`. Use `games_list(search=...)` to find matches first. Games can
share a title, so check the release date and copy the ID or slug you want.

```python
import asyncio
import os

import rawg


async def search(title):
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_list(search=title)
        if not page.results:
            print('No matches')
        for game in page.results:
            print(game.name, game.released, game.id, game.slug)


asyncio.run(search('COCOON'))
```

### Get details by ID or slug

A slug is the last part of a game's URL. For example, the slug for
[Grand Theft Auto V](https://rawg.io/games/grand-theft-auto-v) is
`grand-theft-auto-v`. Replace it with the slug or numeric ID from your search.

```python
import asyncio
import os

import rawg


async def details(game_id):
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        game = await api.games_read(id=game_id)
        print(game.name, game.released, game.rating, game.website)


asyncio.run(details('grand-theft-auto-v'))
```

See [examples/games_api.py](https://github.com/uburuntu/rawg/blob/master/examples/games_api.py)
for concurrent lookups.

## Working with responses

Use `page` and `page_size` to fetch another page. The achievements, movie and
Reddit endpoints return pages. Use `page.results` for the typed items and
`page.count` for the total. A legacy response containing one item still
decodes to the corresponding item model. See the [game examples](docs/GamesApi.md)
and [developer search](docs/DevelopersApi.md).

The server returns fields outside its published schema. Deserialized models
retain these in `additional_properties`, for example
`game.additional_properties.get("description_raw")`. The generated `to_dict()`
and `repr()` still use the declared fields only.

RAWG can echo your API key in pagination links. The client strips the key
from preloaded pagination links. With `_preload_content=False` you receive
the original aiohttp response, including its request URL. Keep raw URLs and
bodies out of logs and public bug reports.

## Development

CI runs the test suite on Python 3.10–3.14. Ordinary CI uses a mock HTTP
transport and requires no API key.

```sh
python -m pip install -e .
python -m unittest discover -s test
```

### Live checks

Set `RAWG_API_KEY` in your environment using a private credential store.
The shorter check makes seven read-only requests. The full check makes 32
requests across all 30 documented routes, including lookups by both ID and
slug. It reports HTTP 401 or 403 on suggestions, Twitch and YouTube as
restricted access, separately from successful decoding. Both checks count
against your [RAWG API quota](https://rawg.io/apidocs).

```sh
python scripts/check_live.py
python scripts/check_live.py --all
```

To run manually on GitHub, configure an Actions secret named `RAWG_API_KEY`
and dispatch **Check live RAWG API** on `master`. Only the live check step
receives the key. The workflow never runs on pull requests.

### Regeneration

The client originated from [OpenAPI Generator](https://openapi-generator.tech)
in November 2022. The current [RAWG schema](https://api.rawg.io/docs/) omits
API key handling, developer search and some paginated responses.
`generate.sh` replaces `rawg/` and `docs/`. If regenerating, use a disposable
checkout and port the hand-written adjustments and async examples before
running the tests.

## Other libraries

**R**: rabiibouhestine/[Rawg](https://github.com/rabiibouhestine/Rawg)

**Python**: laundmo/[rawgpy](https://pypi.org/project/rawgpy)

**Node.js**: orels1/[rawger](https://github.com/orels1/rawger)

## Contact

[![](https://img.shields.io/badge/Telegram-@rm__bk-blue.svg?logo=data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABQAAAAUCAYAAACNiR0NAAAEbklEQVQ4y62US2xUdRjFf%2F%2F%2FfUynnXaGKW15FHnVKm8SRCFB3ZhYRVQSISHKBhKjK2JiTIyuXJC40oUrY%2BJGTZSABomiC0kUFYEIFRWrQi1tmXb6mE7be%2BfOvf%2F7%2F1z0Ydh71t93vpPz5RxlUoujFSOB4dxQQGKFUs2AFRIr9%2FRVzdO%2FVZNVvqPsjqL31%2BYl3icNjh4dDAyNrsPzm%2FL4riZOhRbfwWUeAohAe9ZhrG6af6mYF27X0gPVRHZ6jsYquDxpGAjSJ7rz3om2jHqv2VOLuwtQCwpHA8NvExEXx6JnTg6Eb0%2FU7UpPK3Kewp3bI05hOrEIkHPV1aPduRePbStesAKhseQ8B63V3HRHk8t3o9HLx3unTlRju7KjQVPwFM68chHwNLRlNB0NmtlEtr%2FZO%2FXjlwNBj1aKxM4rjJKUjKv5ZijY2%2FPF8JmuvE%2Fe%2B29gAVqBo6CeCkOBoT3rkFgo14y8%2B%2FCy9bs6sv2rci66HCZcG69lX%2Fq%2B%2FEGrr2lxFbERxAoiggY0Qjk0XB6NGJpN2NORZU3Oo8lRiBX14Z%2FVjypROnc46zqcvRUe7avEhVVNLnVjAcHVEBnL9cmIa%2BMRSzzNqzuWcvrxTk49tpINBZ8%2FKnW6WjzOl2q7LowEewDci6Nh57nh4Lmcq0itRaMYDQ3DMwltjR777sqxv6uFA13Nd1jQOx6R1aAEYmO5Ol5%2FFjjvfnZz5sDgdPJAq68RC4OzCe1ZhyP3t3Ho7jwbij4ApUrITJKybmmOSpRyqxpT8B2SVCj6Dr3j9e0A7ve3wy6FwtOKG1N1jm1v5Y3d7YtKarHhymCVfKPHpuUtAFwZrzMwk7A%2B72OskPcUlZopzHnoaJOKYK2lkHG4NBJy%2FKcxfh2LCGoxlwerrCg0LJIB9FfrRIkFmXtcnFpEJAXQPaubfnQgmK6nFD3FlXLEa%2BdK7Pn4Jt%2FerLCxNcua1qY7%2FLtYqqERsIISYSwwrGh0RwD00c3Fk1taM1%2BVZhJiKyzJaDYub6CaCH8HQjBW4cyv5TsIf5%2BIaHQUqVhEhGpk6Mr75wF0aTZJugv%2Bu1YEY4XUWlIrNHmKn8s1zo7E7Ds1yJMn%2BxcJ%2ByYjChmNFZiqGVobHJ5Y1%2Fw%2BgDsaGnrWNn91qRRe%2BLp%2Feld3a5bEWFY0aM4N1zg9AJ3LGvm8b4pHT9xkdYsHVshqhSPC7Yk6h7YW3%2BlZ2zwAoH4ph6xo9vhhKOg8cmbgulEq197kYUWI5%2BPna%2FAcRX81JjLChmIGC%2FSVa%2BzszPV9un%2FNFoRkZbOHrqfCWJiitRp6ZH1%2Bj68YuTFVJ04FX4GrhNQKUWLpzHl0F3wmaoYbkxH3Lm24%2Bvru9gcLvpPUzHz0FoI%2FW7fE1vYe3lK8b%2B%2FalhNBnFIOEyZDgxXBpEJ5NqE0m5BxVPpQZ%2B6tV3a17xAYGw0NC621WLBKwXQ9pcV3hw9vzh3M%2BWr74ExyMDGy7XaQLHM1srUt2681l5%2Fqyn9shH8mohTf0TgK0vmWVSLC%2F4l%2FAXWxRtaDbtHIAAAAAElFTkSuQmCC)](https://t.me/rm_bk)

---

## RAWG API reference

[RAWG](https://rawg.io/) supplies the game data. Include your key with every
request, attribute RAWG on pages that use its data and check the current
[plans](https://rawg.io/apidocs) and [terms](https://rawg.io/tos_api) for
usage and redistribution limits.

## Documentation for API Endpoints

All URIs are relative to *https://api.rawg.io/api*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*CreatorRolesApi* | [**creator_roles_list**](docs/CreatorRolesApi.md#creator_roles_list) | **GET** /creator-roles | Get a list of creator positions (jobs).
*CreatorsApi* | [**creators_list**](docs/CreatorsApi.md#creators_list) | **GET** /creators | Get a list of game creators.
*CreatorsApi* | [**creators_read**](docs/CreatorsApi.md#creators_read) | **GET** /creators/{id} | Get details of the creator.
*DevelopersApi* | [**developers_list**](docs/DevelopersApi.md#developers_list) | **GET** /developers | Get a list of game developers.
*DevelopersApi* | [**developers_read**](docs/DevelopersApi.md#developers_read) | **GET** /developers/{id} | Get details of the developer.
*GamesApi* | [**games_achievements_read**](docs/GamesApi.md#games_achievements_read) | **GET** /games/{id}/achievements | Get a list of game achievements.
*GamesApi* | [**games_additions_list**](docs/GamesApi.md#games_additions_list) | **GET** /games/{game_pk}/additions | Get a list of DLC&#39;s for the game, GOTY and other editions, companion apps, etc.
*GamesApi* | [**games_development_team_list**](docs/GamesApi.md#games_development_team_list) | **GET** /games/{game_pk}/development-team | Get a list of individual creators that were part of the development team.
*GamesApi* | [**games_game_series_list**](docs/GamesApi.md#games_game_series_list) | **GET** /games/{game_pk}/game-series | Get a list of games that are part of the same series.
*GamesApi* | [**games_list**](docs/GamesApi.md#games_list) | **GET** /games | Get a list of games.
*GamesApi* | [**games_movies_read**](docs/GamesApi.md#games_movies_read) | **GET** /games/{id}/movies | Get a list of game trailers.
*GamesApi* | [**games_parent_games_list**](docs/GamesApi.md#games_parent_games_list) | **GET** /games/{game_pk}/parent-games | Get a list of parent games for DLC&#39;s and editions.
*GamesApi* | [**games_read**](docs/GamesApi.md#games_read) | **GET** /games/{id} | Get details of the game.
*GamesApi* | [**games_reddit_read**](docs/GamesApi.md#games_reddit_read) | **GET** /games/{id}/reddit | Get a list of most recent posts from the game&#39;s subreddit.
*GamesApi* | [**games_screenshots_list**](docs/GamesApi.md#games_screenshots_list) | **GET** /games/{game_pk}/screenshots | Get screenshots for the game.
*GamesApi* | [**games_stores_list**](docs/GamesApi.md#games_stores_list) | **GET** /games/{game_pk}/stores | Get links to the stores that sell the game.
*GamesApi* | [**games_suggested_read**](docs/GamesApi.md#games_suggested_read) | **GET** /games/{id}/suggested | Get a list of visually similar games, available only for business and enterprise API users.
*GamesApi* | [**games_twitch_read**](docs/GamesApi.md#games_twitch_read) | **GET** /games/{id}/twitch | Get streams on Twitch associated with the game, available only for business and enterprise API users.
*GamesApi* | [**games_youtube_read**](docs/GamesApi.md#games_youtube_read) | **GET** /games/{id}/youtube | Get videos from YouTube associated with the game, available only for business and enterprise API users.
*GenresApi* | [**genres_list**](docs/GenresApi.md#genres_list) | **GET** /genres | Get a list of video game genres.
*GenresApi* | [**genres_read**](docs/GenresApi.md#genres_read) | **GET** /genres/{id} | Get details of the genre.
*PlatformsApi* | [**platforms_list**](docs/PlatformsApi.md#platforms_list) | **GET** /platforms | Get a list of video game platforms.
*PlatformsApi* | [**platforms_lists_parents_list**](docs/PlatformsApi.md#platforms_lists_parents_list) | **GET** /platforms/lists/parents | Get a list of parent platforms.
*PlatformsApi* | [**platforms_read**](docs/PlatformsApi.md#platforms_read) | **GET** /platforms/{id} | Get details of the platform.
*PublishersApi* | [**publishers_list**](docs/PublishersApi.md#publishers_list) | **GET** /publishers | Get a list of video game publishers.
*PublishersApi* | [**publishers_read**](docs/PublishersApi.md#publishers_read) | **GET** /publishers/{id} | Get details of the publisher.
*StoresApi* | [**stores_list**](docs/StoresApi.md#stores_list) | **GET** /stores | Get a list of video game storefronts.
*StoresApi* | [**stores_read**](docs/StoresApi.md#stores_read) | **GET** /stores/{id} | Get details of the store.
*TagsApi* | [**tags_list**](docs/TagsApi.md#tags_list) | **GET** /tags | Get a list of tags.
*TagsApi* | [**tags_read**](docs/TagsApi.md#tags_read) | **GET** /tags/{id} | Get details of the tag.


## Documentation For Models

 - [CreatorRolesList200Response](docs/CreatorRolesList200Response.md)
 - [CreatorsList200Response](docs/CreatorsList200Response.md)
 - [Developer](docs/Developer.md)
 - [DeveloperSingle](docs/DeveloperSingle.md)
 - [DevelopersList200Response](docs/DevelopersList200Response.md)
 - [Game](docs/Game.md)
 - [GameEsrbRating](docs/GameEsrbRating.md)
 - [GamePersonList](docs/GamePersonList.md)
 - [GamePlatformMetacritic](docs/GamePlatformMetacritic.md)
 - [GamePlatformsInner](docs/GamePlatformsInner.md)
 - [GamePlatformsInnerPlatform](docs/GamePlatformsInnerPlatform.md)
 - [GamePlatformsInnerRequirements](docs/GamePlatformsInnerRequirements.md)
 - [GameSingle](docs/GameSingle.md)
 - [GameStoreFull](docs/GameStoreFull.md)
 - [GamesDevelopmentTeamList200Response](docs/GamesDevelopmentTeamList200Response.md)
 - [GamesList200Response](docs/GamesList200Response.md)
 - [GamesScreenshotsList200Response](docs/GamesScreenshotsList200Response.md)
 - [GamesStoresList200Response](docs/GamesStoresList200Response.md)
 - [Genre](docs/Genre.md)
 - [GenreSingle](docs/GenreSingle.md)
 - [GenresList200Response](docs/GenresList200Response.md)
 - [Movie](docs/Movie.md)
 - [ParentAchievement](docs/ParentAchievement.md)
 - [Person](docs/Person.md)
 - [PersonSingle](docs/PersonSingle.md)
 - [Platform](docs/Platform.md)
 - [PlatformParentSingle](docs/PlatformParentSingle.md)
 - [PlatformSingle](docs/PlatformSingle.md)
 - [PlatformsList200Response](docs/PlatformsList200Response.md)
 - [PlatformsListsParentsList200Response](docs/PlatformsListsParentsList200Response.md)
 - [Position](docs/Position.md)
 - [Publisher](docs/Publisher.md)
 - [PublisherSingle](docs/PublisherSingle.md)
 - [PublishersList200Response](docs/PublishersList200Response.md)
 - [Reddit](docs/Reddit.md)
 - [ScreenShot](docs/ScreenShot.md)
 - [Store](docs/Store.md)
 - [StoreSingle](docs/StoreSingle.md)
 - [StoresList200Response](docs/StoresList200Response.md)
 - [Tag](docs/Tag.md)
 - [TagSingle](docs/TagSingle.md)
 - [TagsList200Response](docs/TagsList200Response.md)
 - [Twitch](docs/Twitch.md)
 - [Youtube](docs/Youtube.md)
