# GameSingle

Game details from [games_read](GamesApi.md#games_read). The `description`
field can contain HTML. Use `description_raw` when you need plain text.

Optional collections can be `None` when omitted or null. To iterate safely,
use `for genre in game.genres or []:` in your code.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] [readonly] 
**slug** | **str** |  | [optional] [readonly] 
**name** | **str** |  | [optional] [readonly] 
**name_original** | **str** |  | [optional] [readonly] 
**description** | **str** |  | [optional] [readonly] 
**metacritic** | **int** |  | [optional] [readonly] 
**metacritic_platforms** | [**list[GamePlatformMetacritic]**](GamePlatformMetacritic.md) |  | [optional] [readonly] 
**released** | **date** |  | [optional] [readonly] 
**tba** | **bool** |  | [optional] [readonly] 
**updated** | **datetime** |  | [optional] [readonly] 
**background_image** | **str** |  | [optional] [readonly] 
**background_image_additional** | **str** |  | [optional] [readonly] 
**website** | **str** |  | [optional] [readonly] 
**rating** | **float** |  | 
**rating_top** | **int** |  | [optional] [readonly] 
**ratings** | **object** |  | [optional] [readonly] 
**reactions** | **object** |  | [optional] [readonly] 
**added** | **int** |  | [optional] [readonly] 
**added_by_status** | **object** |  | [optional] [readonly] 
**playtime** | **int** | in hours | [optional] [readonly] 
**screenshots_count** | **int** |  | [optional] [readonly] 
**movies_count** | **int** |  | [optional] [readonly] 
**creators_count** | **int** |  | [optional] [readonly] 
**achievements_count** | **int** |  | [optional] [readonly] 
**parent_achievements_count** | **str** |  | [optional] [readonly] 
**reddit_url** | **str** | For example \&quot;https://www.reddit.com/r/uncharted/\&quot; or \&quot;uncharted\&quot; | [optional] [readonly] 
**reddit_name** | **str** |  | [optional] [readonly] 
**reddit_description** | **str** |  | [optional] [readonly] 
**reddit_logo** | **str** |  | [optional] [readonly] 
**reddit_count** | **int** |  | [optional] [readonly] 
**twitch_count** | **str** |  | [optional] [readonly] 
**youtube_count** | **str** |  | [optional] [readonly] 
**reviews_text_count** | **str** |  | [optional] [readonly] 
**ratings_count** | **int** |  | [optional] [readonly] 
**suggestions_count** | **int** |  | [optional] [readonly] 
**alternative_names** | **list[str]** |  | [optional] [readonly] 
**metacritic_url** | **str** | For example \&quot;http://www.metacritic.com/game/playstation-4/the-witcher-3-wild-hunt\&quot; | [optional] [readonly] 
**parents_count** | **int** |  | [optional] [readonly] 
**additions_count** | **int** |  | [optional] [readonly] 
**game_series_count** | **int** |  | [optional] [readonly] 
**esrb_rating** | [**GameEsrbRating**](GameEsrbRating.md) |  | [optional] 
**platforms** | [**list[GamePlatformsInner]**](GamePlatformsInner.md) |  | [optional] 
**genres** | [**list[Genre]**](Genre.md) | Game genres. | [optional] [readonly]
**tags** | [**list[Tag]**](Tag.md) | Tags with their language codes. | [optional] [readonly]
**stores** | [**list[GameStore]**](GameStore.md) | Store listings with nested store metadata. | [optional] [readonly]
**parent_platforms** | [**list[GamePlatformsInner]**](GamePlatformsInner.md) | Platform families. Use `entry.platform.name` for the display name. | [optional] [readonly]
**reviews_count** | **int** | Number of reviews. | [optional] [readonly]
**developers** | [**list[Developer]**](Developer.md) | Studios that developed the game. | [optional] [readonly]
**publishers** | [**list[Publisher]**](Publisher.md) | Publishers of the game. | [optional] [readonly]
**description_raw** | **str** | Plain-text version of the description. | [optional] [readonly]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


