![rawg — a pixel explorer overlooking a moonlit valley](https://raw.githubusercontent.com/uburuntu/rawg/master/.github/rawg.svg)

[![PyPI version](https://img.shields.io/pypi/v/rawg?color=087e76)](https://pypi.org/project/rawg/)
[![Python CI](https://github.com/uburuntu/rawg/actions/workflows/ci.yml/badge.svg)](https://github.com/uburuntu/rawg/actions/workflows/ci.yml)
[![Live API checks](https://github.com/uburuntu/rawg/actions/workflows/live.yml/badge.svg?branch=master)](https://github.com/uburuntu/rawg/actions/workflows/live.yml)

**rawg** is an async Python client for the [RAWG video games database](https://rawg.io/).
Find a game by title, look up its developers and release date, or browse screenshots,
trailers and achievements. One `AsyncClient` shares a connection pool across all 30 endpoints.

[Quickstart](#getting-started) · [Search](#search-by-title) · [Pagination](#browse-multiple-pages) · [API reference](#documentation-for-api-endpoints) · [Release notes](https://github.com/uburuntu/rawg/releases)

## Getting started

```sh
python -m pip install rawg
```

Get a [RAWG API key](https://rawg.io/apidocs) and set the `RAWG_API_KEY` environment
variable. The client reads it automatically. You can also pass `api_key=` explicitly.

```python
import asyncio
import rawg


async def main():
    async with rawg.AsyncClient() as client:
        game = await client.game("portal-2")
        print(game.name, game.released)
        print(", ".join(studio.name for studio in game.developers or []))


asyncio.run(main())
```

```text
Portal 2 2011-04-18
Valve Software
```

Use the same client for multiple requests. The following snippets run inside the
`async with` block above. See also the [complete example with concurrent lookups](https://github.com/uburuntu/rawg/blob/master/examples/games_api.py).

## Search by title

`game()` accepts a numeric ID or a URL slug such as `portal-2`. A display title like
`COCOON` can return a 404. Search first and check the release year to distinguish
games with the same name.

```python
page = await client.search("COCOON", page_size=5)
for hit in page.results:
    print(hit.name, hit.released, hit.id, hit.slug)
```

Pass the chosen `hit.id` or `hit.slug` to `await client.game(...)` for the full record.

## Browse multiple pages

```python
async for game in client.iter_games(
    genres=["puzzle", "adventure"], ordering="-rating", limit=25, page_size=10
):
    print(game.name, game.rating)
```

`limit` caps the total number of games (default 20). `page_size` controls how many
you request at once. The iterator fetches the next page only when you need it.
Both `search()` and `iter_games()` accept [game filters](docs/GamesApi.md#games_list),
including platforms, genres, dates and ordering.

## Working with responses

| What you need | Where to find it |
| --- | --- |
| A page of matches | `page.results` holds the current items. `page.count` gives the total. |
| [Search results](docs/Game.md) | `game.genres`, `game.tags`, `game.platforms`, `game.short_screenshots` |
| [Game details](docs/GameSingle.md) | `game.developers`, `game.publishers`, `game.website`, `game.description_raw` for plain text |
| [Storefronts](docs/GameStore.md) | Each entry in `game.stores` has a nested `store` with its name and slug. |
| Fields outside the schema | `game.additional_properties` keeps them separate from the fields in `to_dict()`. |

Optional fields can be `None`. Use `game.genres or []` when iterating over an optional list.

## Documentation for API endpoints

All nine groups are available on `AsyncClient`. For example, to get the first three
achievements for a game, use the [games API](docs/GamesApi.md).

```python
awards = await client.games.games_achievements_read(id="portal-2", page_size=3)
for award in awards.results:
    print(award.name, award.percent)
```

| Client group | Methods and examples |
| --- | --- |
| [`client.games`](docs/GamesApi.md) | [Search](docs/GamesApi.md#games_list), [details](docs/GamesApi.md#games_read), [screenshots](docs/GamesApi.md#games_screenshots_list), [trailers](docs/GamesApi.md#games_movies_read), [achievements](docs/GamesApi.md#games_achievements_read), [store links](docs/GamesApi.md#games_stores_list) |
| [`client.developers`](docs/DevelopersApi.md) | [Find a studio by name](docs/DevelopersApi.md#developers_list) or [look it up by ID](docs/DevelopersApi.md#developers_read) |
| [`client.publishers`](docs/PublishersApi.md) | [Browse publishers](docs/PublishersApi.md#publishers_list) and [read a profile](docs/PublishersApi.md#publishers_read) |
| [`client.creators`](docs/CreatorsApi.md) | [Find individual creators](docs/CreatorsApi.md#creators_list) and [read a biography](docs/CreatorsApi.md#creators_read) |
| [`client.creator_roles`](docs/CreatorRolesApi.md) | [List roles](docs/CreatorRolesApi.md#creator_roles_list) in game development |
| [`client.platforms`](docs/PlatformsApi.md) | [Platforms](docs/PlatformsApi.md#platforms_list), [details](docs/PlatformsApi.md#platforms_read) and [platform families](docs/PlatformsApi.md#platforms_lists_parents_list) |
| [`client.stores`](docs/StoresApi.md) | [Browse storefronts](docs/StoresApi.md#stores_list) and [get store details](docs/StoresApi.md#stores_read) |
| [`client.genres`](docs/GenresApi.md) | [List genres](docs/GenresApi.md#genres_list) and [get a genre by ID](docs/GenresApi.md#genres_read) |
| [`client.tags`](docs/TagsApi.md) | [List tags](docs/TagsApi.md#tags_list) and [get a tag by ID](docs/TagsApi.md#tags_read) |

More game endpoints cover the [development team](docs/GamesApi.md#games_development_team_list),
[series](docs/GamesApi.md#games_game_series_list), [DLC and editions](docs/GamesApi.md#games_additions_list),
[parent games](docs/GamesApi.md#games_parent_games_list) and [Reddit posts](docs/GamesApi.md#games_reddit_read).
Access to [suggestions](docs/GamesApi.md#games_suggested_read), [Twitch](docs/GamesApi.md#games_twitch_read)
and [YouTube](docs/GamesApi.md#games_youtube_read) depends on your API key.

### Upgrading from 1.2

Existing `Configuration`, `ApiClient` and `GamesApi` code works with 1.3.0.
Achievements, trailers and Reddit posts now decode as pages when RAWG returns a
list. Read `.results` for the items. A single-item response still returns its original model.

### Errors and timeouts

Catch `rawg.ApiException` and inspect `exc.status` for HTTP failures.
`AsyncClient` uses a 30-second timeout. Set `AsyncClient(timeout=15)` to change it
or pass `_request_timeout=(5, 10)` to an endpoint method for separate connection and read limits.

Keep your key private. The client removes API keys from preloaded pagination links
and disables automatic redirects. With `_preload_content=False`, the raw aiohttp
response can contain your key in its URL. Keep it out of logs and bug reports.

## Development

CI tests Python 3.10–3.14. The offline suite needs no API key.

```sh
python -m pip install -e .
python -m unittest discover -s test
```

### Live checks

With `RAWG_API_KEY` set, run one of the following from the repository root.
Each request counts toward your [quota](https://rawg.io/apidocs).

```sh
python scripts/check_live.py        # 7 requests
python scripts/check_live.py --all  # 32 requests across 30 endpoints
```

The [manual GitHub workflow](https://github.com/uburuntu/rawg/actions/workflows/live.yml)
runs on `master` with the repository secret. It reports HTTP 401 or 403 for
suggestions, Twitch and YouTube separately from successful checks.

### Regeneration

`./generate.sh` runs the OpenAPI Generator CLI in a separate directory.
Compare the output with the [client and model reference](https://github.com/uburuntu/rawg/tree/master/docs)
before applying changes. The [published schema](https://api.rawg.io/docs/) omits
API key handling, developer search and some paginated responses.

---

Game data and images come from [RAWG](https://rawg.io/). Link back to RAWG on
pages that use its data and review the [API terms](https://rawg.io/tos_api) for your project.
