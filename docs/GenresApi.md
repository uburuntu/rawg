# rawg.GenresApi

All URIs are relative to *https://api.rawg.io/api*

Set the `RAWG_API_KEY` environment variable to your [RAWG API key](https://rawg.io/apidocs)
before running these examples.

Method | HTTP request | Description
------------- | ------------- | -------------
[**genres_list**](GenresApi.md#genres_list) | **GET** /genres | Get a list of video game genres.
[**genres_read**](GenresApi.md#genres_read) | **GET** /genres/{id} | Get details of the genre.


# **genres_list**
> GenresList200Response genres_list(ordering=ordering, page=page, page_size=page_size)

Get a list of video game genres.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GenresApi(client)
        page = await api.genres_list(page_size=5)
        for genre in page.results:
            print(genre.id, genre.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**GenresList200Response**](GenresList200Response.md)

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

# **genres_read**
> GenreSingle genres_read(id)

Get details of the genre.

Use an ID from [genres_list](#genres_list).

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.GenresApi(client)
        genre = await api.genres_read(id=4)
        print(genre.name, genre.games_count)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this Genre. | 

### Return type

[**GenreSingle**](GenreSingle.md)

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

