# rawg.StoresApi

All URIs are relative to *https://api.rawg.io/api*

Set the `RAWG_API_KEY` environment variable to your [RAWG API key](https://rawg.io/apidocs)
before running these examples.

Method | HTTP request | Description
------------- | ------------- | -------------
[**stores_list**](StoresApi.md#stores_list) | **GET** /stores | Get a list of video game storefronts.
[**stores_read**](StoresApi.md#stores_read) | **GET** /stores/{id} | Get details of the store.


# **stores_list**
> StoresList200Response stores_list(ordering=ordering, page=page, page_size=page_size)

Get a list of video game storefronts.

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.StoresApi(client)
        page = await api.stores_list(page_size=5)
        for store in page.results:
            print(store.id, store.name)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ordering** | **str**| Which field to use when ordering the results. | [optional] 
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**StoresList200Response**](StoresList200Response.md)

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

# **stores_read**
> StoreSingle stores_read(id)

Get details of the store.

Use an ID from [stores_list](#stores_list).

### Example

```python
import asyncio
import os

import rawg


async def main():
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.StoresApi(client)
        store = await api.stores_read(id=1)
        print(store.name, store.games_count)


asyncio.run(main())
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this Store. | 

### Return type

[**StoreSingle**](StoreSingle.md)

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

