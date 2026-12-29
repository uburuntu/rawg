# rawg.PlatformsApi

All URIs are relative to *https://api.rawg.io/api*

Set the `RAWG_API_KEY` environment variable to your [RAWG API key](https://rawg.io/apidocs)
before running these examples.

Method | HTTP request | Description
------------- | ------------- | -------------
[**platforms_list**](PlatformsApi.md#platforms_list) | **GET** /platforms | Get a list of video game platforms.
[**platforms_lists_parents_list**](PlatformsApi.md#platforms_lists_parents_list) | **GET** /platforms/lists/parents | Get a list of parent platforms.
[**platforms_read**](PlatformsApi.md#platforms_read) | **GET** /platforms/{id} | Get details of the platform.


# **platforms_list**
> PlatformsList200Response platforms_list(ordering=ordering, page=page, page_size=page_size)

Get a list of video game platforms.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.PlatformsApi(client)
        page = await api.platforms_list(page_size=5)
        for platform in page.results:
            print(platform.id, platform.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**PlatformsList200Response**](PlatformsList200Response.md)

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

# **platforms_lists_parents_list**
> PlatformsListsParentsList200Response platforms_lists_parents_list(ordering=ordering, page=page, page_size=page_size)

Get a list of parent platforms.

For instance, for PS2 and PS4 the “parent platform” is PlayStation.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.PlatformsApi(client)
        page = await api.platforms_lists_parents_list(page_size=5)
        for parent in page.results:
            print(parent.id, parent.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**PlatformsListsParentsList200Response**](PlatformsListsParentsList200Response.md)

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

# **platforms_read**
> PlatformSingle platforms_read(id)

Get details of the platform.

Use an ID from [platforms_list](#platforms_list).

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.PlatformsApi(client)
        platform = await api.platforms_read(id=4)
        print(platform.name, platform.games_count)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this Platform. | 

### Return type

[**PlatformSingle**](PlatformSingle.md)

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

