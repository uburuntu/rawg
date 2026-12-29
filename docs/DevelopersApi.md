# rawg.DevelopersApi

All URIs are relative to *https://api.rawg.io/api*

Set the `RAWG_API_KEY` environment variable to your [RAWG API key](https://rawg.io/apidocs)
before running these examples.

Method | HTTP request | Description
------------- | ------------- | -------------
[**developers_list**](DevelopersApi.md#developers_list) | **GET** /developers | Get a list of game developers.
[**developers_read**](DevelopersApi.md#developers_read) | **GET** /developers/{id} | Get details of the developer.


# **developers_list**
> DevelopersList200Response developers_list(page=page, page_size=page_size, search=search)

List developers or search by name, as in the [RAWG examples](https://rawg.io/apidocs).
Use the ID of the developer you want for [developers_read](#developers_read).

### Example

```python
import asyncio
import os

import rawg


async def search(name):
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.DevelopersApi(client)
        page = await api.developers_list(search=name, page_size=5)
        for developer in page.results:
            print(developer.id, developer.name)


asyncio.run(search('Annapurna Interactive'))
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional]
 **search** | **str**| Developer name to search for. | [optional]

### Return type

[**DevelopersList200Response**](DevelopersList200Response.md)

### Authorization

Pass a [RAWG API key](https://rawg.io/apidocs) in the client configuration.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **developers_read**
> DeveloperSingle developers_read(id)

Look up a developer by ID. Replace `15` with an ID from [developers_list](#developers_list).

### Example

```python
import asyncio
import os

import rawg


async def details(developer_id):
    config = rawg.Configuration(api_key={'key': os.environ['RAWG_API_KEY']})
    async with rawg.ApiClient(config) as client:
        api = rawg.DevelopersApi(client)
        developer = await api.developers_read(id=developer_id)
        print(developer.name, developer.games_count)


asyncio.run(details(15))
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this Developer. | 

### Return type

[**DeveloperSingle**](DeveloperSingle.md)

### Authorization

Pass a [RAWG API key](https://rawg.io/apidocs) in the client configuration.

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

