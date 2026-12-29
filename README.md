# rawg

[![PyPI](https://img.shields.io/pypi/v/rawg.svg)](https://pypi.org/project/rawg/)
[![Python CI](https://github.com/uburuntu/rawg/actions/workflows/ci.yml/badge.svg)](https://github.com/uburuntu/rawg/actions/workflows/ci.yml)

Search the [RAWG video games database](https://rawg.io/), look up release dates,
browse achievements and find storefronts from Python. One async client shares a
connection pool across [all 30 endpoints](https://github.com/uburuntu/rawg#documentation-for-api-endpoints).

## Getting started

```sh
python -m pip install rawg
```

Get a [RAWG API key](https://rawg.io/apidocs) and set `RAWG_API_KEY` in your
environment. You can also pass a key directly with `rawg.AsyncClient(api_key=...)`.
The examples use `asyncio.run` (Python 3.7+).

### Search by title and look up a game

```python
import asyncio

import rawg


async def main():
    async with rawg.AsyncClient() as client:
        page = await client.search("COCOON", page_size=5)
        for match in page.results:
            print(match.name, match.released, match.id, match.slug)

        game = await client.game("portal-2")
        print(game.name, game.rating, game.website)
        print([genre.name for genre in game.genres or []])


asyncio.run(main())
```

Several games can share a title. Passing a display name such as `COCOON`
to a detail endpoint can produce a 404. Check the search results and pass
the numeric ID or URL slug of the game you want to `client.game()`.
For concurrent lookups, see [examples/games_api.py](https://github.com/uburuntu/rawg/blob/master/examples/games_api.py).

### Browse more than one page

```python
import asyncio

import rawg


async def main():
    async with rawg.AsyncClient(timeout=15) as client:
        async for game in client.iter_games(genres=["puzzle", "adventure"],
                                            ordering="-rating", limit=25, page_size=10):
            print(game.name, game.released)


asyncio.run(main())
```

`iter_games()` starts at page one and stops at the end of the results or
the given limit (default 20). It fetches pages on demand. Breaking out of
the loop early saves requests. Supply a title as the first argument to search
across pages. Both methods accept [games_list filters](https://github.com/uburuntu/rawg/blob/master/docs/GamesApi.md#games_list)
and convert lists and tuples to comma-separated values.

### Existing code and other endpoints

`Configuration`, `ApiClient` and the endpoint classes still work. Each group
is also available on `AsyncClient` as `games`, `developers`, `creators`,
`creator_roles`, `genres`, `platforms`, `publishers`, `stores` or `tags`.

```python
import asyncio

import rawg


async def main():
    async with rawg.AsyncClient() as client:
        studios = await client.developers.developers_list(search="Electronic Arts")
        print([studio.name for studio in studios.results])
        awards = await client.games.games_achievements_read(id="portal-2", page_size=3)
        for award in awards.results:
            print(award.name, award.percent)


asyncio.run(main())
```

## Working with responses

- Games expose `genres`, `tags`, `parent_platforms`, `stores` and `reviews_count`.
  Results can include `short_screenshots`. Details also expose `developers`,
  `publishers` and plain text in `description_raw`. Fields that RAWG omits are
  `None`. A storefront's name is available as `listing.store.name`.
- Achievements, trailers and Reddit posts now decode as typed pages. Pass
  `page` and `page_size` for a specific page. Use `page.results` for its items
  and `page.count` for the total. A legacy single-item response still decodes
  to the corresponding item model.
- Fields absent from the model are kept in `additional_properties` on decoded
  objects. `to_dict()` and `repr()` include only declared fields.
- Catch `rawg.ApiException` for HTTP failures and check `exc.status`. The
  default request timeout for `AsyncClient` is 30 seconds. Endpoint methods
  accept `_request_timeout` as seconds or a pair of connect and read timeouts.
- RAWG can echo API keys in pagination links. The client strips keys from
  preloaded pagination links and does not follow redirects. With
  `_preload_content=False` you receive the original aiohttp response, including
  its request URL. Keep raw URLs and bodies out of logs and public bug reports.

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
Run `./generate.sh` to build a separate reference tree with the OpenAPI
Generator CLI. Review its diff and port changes selectively. The working
client, docs and tests are left in place.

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
 - [GameStore](docs/GameStore.md)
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
