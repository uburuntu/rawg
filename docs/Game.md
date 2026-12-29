# Game

A summary in a [games_list](GamesApi.md#games_list) page. Use the game's ID
or slug with [games_read](GamesApi.md#games_read) to get a [GameSingle](GameSingle.md)
with developers, publishers and a plain-text description.

Optional collections can be `None` when omitted or null. To iterate safely,
use `for genre in game.genres or []:` in your code.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] [readonly] 
**slug** | **str** |  | [optional] [readonly] 
**name** | **str** |  | [optional] [readonly] 
**released** | **date** |  | [optional] [readonly] 
**tba** | **bool** |  | [optional] [readonly] 
**background_image** | **str** |  | [optional] [readonly] 
**rating** | **float** |  | 
**rating_top** | **int** |  | [optional] [readonly] 
**ratings** | **object** |  | [optional] [readonly] 
**ratings_count** | **int** |  | [optional] [readonly] 
**reviews_text_count** | **str** |  | [optional] [readonly] 
**added** | **int** |  | [optional] [readonly] 
**added_by_status** | **object** |  | [optional] [readonly] 
**metacritic** | **int** |  | [optional] [readonly] 
**playtime** | **int** | in hours | [optional] [readonly] 
**suggestions_count** | **int** |  | [optional] [readonly] 
**updated** | **datetime** |  | [optional] [readonly] 
**esrb_rating** | [**GameEsrbRating**](GameEsrbRating.md) |  | [optional] 
**platforms** | [**list[GamePlatformsInner]**](GamePlatformsInner.md) |  | [optional] 
**genres** | [**list[Genre]**](Genre.md) | Game genres. | [optional] [readonly]
**tags** | [**list[Tag]**](Tag.md) | Tags with their language codes. | [optional] [readonly]
**stores** | [**list[GameStore]**](GameStore.md) | Store listings with nested store metadata. | [optional] [readonly]
**parent_platforms** | [**list[GamePlatformsInner]**](GamePlatformsInner.md) | Platform families. Use `entry.platform.name` for the display name. | [optional] [readonly]
**reviews_count** | **int** | Number of reviews. | [optional] [readonly]
**short_screenshots** | [**list[ScreenShot]**](ScreenShot.md) | Preview images. Use [games_screenshots_list](GamesApi.md#games_screenshots_list) for the full list. | [optional] [readonly]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


