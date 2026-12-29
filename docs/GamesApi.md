# rawg.GamesApi

All URIs are relative to *https://api.rawg.io/api*

Set the `RAWG_API_KEY` environment variable to your [RAWG API key](https://rawg.io/apidocs)
before running these examples.

Method | HTTP request | Description
------------- | ------------- | -------------
[**games_achievements_read**](GamesApi.md#games_achievements_read) | **GET** /games/{id}/achievements | Get a list of game achievements.
[**games_additions_list**](GamesApi.md#games_additions_list) | **GET** /games/{game_pk}/additions | List downloadable content, editions and companion apps.
[**games_development_team_list**](GamesApi.md#games_development_team_list) | **GET** /games/{game_pk}/development-team | Get a list of individual creators that were part of the development team.
[**games_game_series_list**](GamesApi.md#games_game_series_list) | **GET** /games/{game_pk}/game-series | Get a list of games that are part of the same series.
[**games_list**](GamesApi.md#games_list) | **GET** /games | Get a list of games.
[**games_movies_read**](GamesApi.md#games_movies_read) | **GET** /games/{id}/movies | Get a list of game trailers.
[**games_parent_games_list**](GamesApi.md#games_parent_games_list) | **GET** /games/{game_pk}/parent-games | List parent games for downloadable content and editions.
[**games_read**](GamesApi.md#games_read) | **GET** /games/{id} | Get details of the game.
[**games_reddit_read**](GamesApi.md#games_reddit_read) | **GET** /games/{id}/reddit | Get a list of most recent posts from the game&#39;s subreddit.
[**games_screenshots_list**](GamesApi.md#games_screenshots_list) | **GET** /games/{game_pk}/screenshots | Get screenshots for the game.
[**games_stores_list**](GamesApi.md#games_stores_list) | **GET** /games/{game_pk}/stores | Get links to the stores that sell the game.
[**games_suggested_read**](GamesApi.md#games_suggested_read) | **GET** /games/{id}/suggested | Get visually similar games. Access can depend on your API plan.
[**games_twitch_read**](GamesApi.md#games_twitch_read) | **GET** /games/{id}/twitch | Get streams on Twitch associated with the game. Access can depend on your API plan.
[**games_youtube_read**](GamesApi.md#games_youtube_read) | **GET** /games/{id}/youtube | Get videos from YouTube associated with the game. Access can depend on your API plan.


# **games_achievements_read**
> GamesAchievementsList200Response games_achievements_read(id, page=page, page_size=page_size)

Get a list of game achievements.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        response = await api.games_achievements_read(id=4200, page=1, page_size=5)
        items = [response] if isinstance(response, rawg.ParentAchievement) else response.results
        for achievement in items:
            print(achievement.name, achievement.percent)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int** or **str** | Game ID or slug. |
 **page** | **int** | Page number, starting at 1. | [optional]
 **page_size** | **int** | Number of results per page. | [optional]

### Return type

`GamesAchievementsList200Response` exposes `count`, `next`, `previous` and a `results` list of
[**ParentAchievement**](ParentAchievement.md) objects. If RAWG returns a legacy single item,
the client returns that `ParentAchievement` directly.

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_additions_list**
> GamesList200Response games_additions_list(game_pk, page=page, page_size=page_size)

List downloadable content, editions and companion apps.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_additions_list(game_pk='4200', page_size=5)
        for addition in page.results:
            print(addition.id, addition.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_pk** | **str** | Game ID from [games_list](#games_list). |
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GamesList200Response**](GamesList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_development_team_list**
> GamesDevelopmentTeamList200Response games_development_team_list(game_pk, ordering=ordering, page=page, page_size=page_size)

Get a list of individual creators that were part of the development team.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_development_team_list(game_pk='4200', page_size=5)
        for creator in page.results:
            print(creator.id, creator.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_pk** | **str** | Game ID from [games_list](#games_list). |
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GamesDevelopmentTeamList200Response**](GamesDevelopmentTeamList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_game_series_list**
> GamesList200Response games_game_series_list(game_pk, page=page, page_size=page_size)

Get a list of games that are part of the same series.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_game_series_list(game_pk='4200', page_size=5)
        for game in page.results:
            print(game.id, game.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_pk** | **str** | Game ID from [games_list](#games_list). |
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GamesList200Response**](GamesList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_list**
> GamesList200Response games_list(page=page, page_size=page_size, search=search, search_precise=search_precise, search_exact=search_exact, parent_platforms=parent_platforms, platforms=platforms, stores=stores, developers=developers, publishers=publishers, genres=genres, tags=tags, creators=creators, dates=dates, updated=updated, platforms_count=platforms_count, metacritic=metacritic, exclude_collection=exclude_collection, exclude_additions=exclude_additions, exclude_parents=exclude_parents, exclude_game_series=exclude_game_series, exclude_stores=exclude_stores, ordering=ordering)

Get a list of games.

### Example

Use the [async client](../README.md#find-a-game-by-title) to search by display title.

```python
page = await api.games_list(search='COCOON')
for game in page.results:
    print(game.name, game.released, game.id, game.slug)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 
 **search** | **str**| Search query. | [optional] 
 **search_precise** | **bool**| Disable fuzziness for the search query. | [optional] 
 **search_exact** | **bool**| Mark the search query as exact. | [optional] 
 **parent_platforms** | **str**| Filter by parent platforms, for example: &#x60;1,2,3&#x60;. | [optional] 
 **platforms** | **str**| Filter by platforms, for example: &#x60;4,5&#x60;. | [optional] 
 **stores** | **str**| Filter by stores, for example: &#x60;5,6&#x60;. | [optional] 
 **developers** | **str**| Filter by developers, for example: &#x60;1612,18893&#x60; or &#x60;valve-software,feral-interactive&#x60;. | [optional] 
 **publishers** | **str**| Filter by publishers, for example: &#x60;354,20987&#x60; or &#x60;electronic-arts,microsoft-studios&#x60;. | [optional] 
 **genres** | **str**| Filter by genres, for example: &#x60;4,51&#x60; or &#x60;action,indie&#x60;. | [optional] 
 **tags** | **str**| Filter by tags, for example: &#x60;31,7&#x60; or &#x60;singleplayer,multiplayer&#x60;. | [optional] 
 **creators** | **str**| Filter by creators, for example: &#x60;78,28&#x60; or &#x60;cris-velasco,mike-morasky&#x60;. | [optional] 
 **dates** | **str**| Filter by a release date, for example: &#x60;2010-01-01,2018-12-31.1960-01-01,1969-12-31&#x60;. | [optional] 
 **updated** | **str**| Filter by an update date, for example: &#x60;2020-12-01,2020-12-31&#x60;. | [optional] 
 **platforms_count** | **int**| Filter by platforms count, for example: &#x60;1&#x60;. | [optional] 
 **metacritic** | **str**| Filter by a metacritic rating, for example: &#x60;80,100&#x60;. | [optional] 
 **exclude_collection** | **int**| Exclude games from a particular collection, for example: &#x60;123&#x60;. | [optional] 
 **exclude_additions** | **bool**| Exclude additions. | [optional] 
 **exclude_parents** | **bool**| Exclude games which have additions. | [optional] 
 **exclude_game_series** | **bool**| Exclude games which included in a game series. | [optional] 
 **exclude_stores** | **str**| Exclude stores, for example: &#x60;5,6&#x60;. | [optional] 
 **ordering** | **str**| Available fields: &#x60;name&#x60;, &#x60;released&#x60;, &#x60;added&#x60;, &#x60;created&#x60;, &#x60;updated&#x60;, &#x60;rating&#x60;, &#x60;metacritic&#x60;. You can reverse the sort order adding a hyphen, for example: &#x60;-released&#x60;. | [optional] 

### Return type

[**GamesList200Response**](GamesList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_movies_read**
> GamesMoviesList200Response games_movies_read(id, page=page, page_size=page_size)

Get a list of game trailers.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        response = await api.games_movies_read(id='grand-theft-auto-v', page=1, page_size=5)
        items = [response] if isinstance(response, rawg.Movie) else response.results
        for trailer in items:
            print(trailer.id, trailer.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int** or **str** | Game ID or slug. |
 **page** | **int** | Page number, starting at 1. | [optional]
 **page_size** | **int** | Number of results per page. | [optional]

### Return type

`GamesMoviesList200Response` exposes `count`, `next`, `previous` and a `results` list of
[**Movie**](Movie.md) objects. If RAWG returns a legacy single item,
the client returns that `Movie` directly.

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_parent_games_list**
> GamesList200Response games_parent_games_list(game_pk, page=page, page_size=page_size)

List parent games for downloadable content and editions.

Replace `4200` with the ID of a DLC or edition from [games_additions_list](#games_additions_list).
A base game can have an empty list of parents.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_parent_games_list(game_pk='4200', page_size=5)
        for parent in page.results:
            print(parent.id, parent.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_pk** | **str** | Game ID from [games_list](#games_list). |
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GamesList200Response**](GamesList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_read**
> GameSingle games_read(id)

Get details of the game.

### Example

Pass the ID or slug from a [search result](#games_list) to the [async client](../README.md#get-details-by-id-or-slug).

```python
game = await api.games_read(id='grand-theft-auto-v')
print(game.name, game.released, game.rating, game.website)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| An ID or a slug identifying this Game. | 

### Return type

[**GameSingle**](GameSingle.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_reddit_read**
> GamesRedditList200Response games_reddit_read(id, page=page, page_size=page_size)

Get a list of most recent posts from the game's subreddit.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        response = await api.games_reddit_read(id='portal-2', page=1, page_size=5)
        items = [response] if isinstance(response, rawg.Reddit) else response.results
        for post in items:
            print(post.id, post.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int** or **str** | Game ID or slug. |
 **page** | **int** | Page number, starting at 1. | [optional]
 **page_size** | **int** | Number of results per page. | [optional]

### Return type

`GamesRedditList200Response` exposes `count`, `next`, `previous` and a `results` list of
[**Reddit**](Reddit.md) objects. If RAWG returns a legacy single item,
the client returns that `Reddit` directly.

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_screenshots_list**
> GamesScreenshotsList200Response games_screenshots_list(game_pk, ordering=ordering, page=page, page_size=page_size)

Get screenshots for the game.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_screenshots_list(game_pk='4200', page_size=5)
        for shot in page.results:
            print(shot.id, shot.width, shot.height)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_pk** | **str** | Game ID from [games_list](#games_list). |
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GamesScreenshotsList200Response**](GamesScreenshotsList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_stores_list**
> GamesStoresList200Response games_stores_list(game_pk, ordering=ordering, page=page, page_size=page_size)

Get links to the stores that sell the game.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        page = await api.games_stores_list(game_pk='4200', page_size=5)
        for link in page.results:
            print(link.store_id, link.game_id)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **game_pk** | **str** | Game ID from [games_list](#games_list). |
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GamesStoresList200Response**](GamesStoresList200Response.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_suggested_read**
> GameSingle games_suggested_read(id)

Get visually similar games.

Access can depend on your [RAWG API plan](https://rawg.io/apidocs). If you get
HTTP 401, check your key and whether your plan includes this endpoint.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        try:
            game = await api.games_suggested_read(id='portal-2')
        except rawg.ApiException as exc:
            print('Request failed with HTTP status', exc.status)
        else:
            print(game.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| An ID or a slug identifying this Game. | 

### Return type

[**GameSingle**](GameSingle.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**401** | Check your API key and plan access. | - |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_twitch_read**
> Twitch games_twitch_read(id)

Get streams on Twitch associated with the game.

Access can depend on your [RAWG API plan](https://rawg.io/apidocs). If you get
HTTP 401, check your key and whether your plan includes this endpoint.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        try:
            stream = await api.games_twitch_read(id='portal-2')
        except rawg.ApiException as exc:
            print('Request failed with HTTP status', exc.status)
        else:
            print(stream.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| An ID or a slug identifying this Game. | 

### Return type

[**Twitch**](Twitch.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**401** | Check your API key and plan access. | - |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **games_youtube_read**
> Youtube games_youtube_read(id)

Get videos from YouTube associated with the game.

Access can depend on your [RAWG API plan](https://rawg.io/apidocs). If you get
HTTP 401, check your key and whether your plan includes this endpoint.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GamesApi(client)
        try:
            video = await api.games_youtube_read(id='portal-2')
        except rawg.ApiException as exc:
            print('Request failed with HTTP status', exc.status)
        else:
            print(video.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| An ID or a slug identifying this Game. | 

### Return type

[**Youtube**](Youtube.md)

### Authorization

The client sends your [RAWG API key](https://rawg.io/apidocs) in the `key` query parameter on every request.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**401** | Check your API key and plan access. | - |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

