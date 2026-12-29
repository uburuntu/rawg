# rawg.TagsApi

All URIs are relative to *https://api.rawg.io/api*

Set the `RAWG_API_KEY` environment variable to your [RAWG API key](https://rawg.io/apidocs)
before running these examples.

Method | HTTP request | Description
------------- | ------------- | -------------
[**tags_list**](TagsApi.md#tags_list) | **GET** /tags | Get a list of tags.
[**tags_read**](TagsApi.md#tags_read) | **GET** /tags/{id} | Get details of the tag.


# **tags_list**
> TagsList200Response tags_list(page=page, page_size=page_size)

Get a list of tags.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.TagsApi(client)
        page = await api.tags_list(page_size=5)
        for tag in page.results:
            print(tag.id, tag.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**TagsList200Response**](TagsList200Response.md)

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

# **tags_read**
> TagSingle tags_read(id)

Get details of the tag.

Use an ID from [tags_list](#tags_list).

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.TagsApi(client)
        tag = await api.tags_read(id=31)
        print(tag.name, tag.games_count)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this Tag. | 

### Return type

[**TagSingle**](TagSingle.md)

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

