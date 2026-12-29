# GameStore

A store listing embedded in a [Game](Game.md) or [GameSingle](GameSingle.md).
Read `listing.store.id` for the store's ID. The optional `listing.id` belongs
to the listing for that game. A search result can include only the nested store.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | ID of the game listing. | [optional] [readonly]
**url** | **str** | Link to the game's store page, when available. | [optional] [readonly]
**store** | [**Store**](Store.md) | Store name, ID, slug and other metadata. | [optional] [readonly]

The separate [games_stores_list](GamesApi.md#games_stores_list) endpoint
returns [GameStoreFull](GameStoreFull.md) entries with a flat `store_id`.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints)
