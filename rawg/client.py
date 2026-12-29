"""Convenience API for common RAWG queries."""

import math
import os
from typing import AsyncIterator, Optional, Union

from rawg.api.creator_roles_api import CreatorRolesApi
from rawg.api.creators_api import CreatorsApi
from rawg.api.developers_api import DevelopersApi
from rawg.api.games_api import GamesApi
from rawg.api.genres_api import GenresApi
from rawg.api.platforms_api import PlatformsApi
from rawg.api.publishers_api import PublishersApi
from rawg.api.stores_api import StoresApi
from rawg.api.tags_api import TagsApi
from rawg.api_client import ApiClient
from rawg.configuration import Configuration
from rawg.exceptions import ApiKeyError, ApiValueError
from rawg.models.game import Game
from rawg.models.game_single import GameSingle
from rawg.models.games_list200_response import GamesList200Response


def _positive_integer(name, value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ApiValueError('{} must be a positive integer'.format(name))


def _title(value):
    if not isinstance(value, str) or not value.strip():
        raise ApiValueError('Expected a non-empty game title')
    return value.strip()


def _filters(filters):
    """Accept Python sequences where RAWG expects a comma-separated string."""
    for name, value in filters.items():
        if name.startswith('_') or name == 'async_req':
            raise ApiValueError('Use games.games_list for low-level request options')
        if isinstance(value, (list, tuple)):
            yield name, ','.join(map(str, value))
        else:
            yield name, value


class AsyncClient(ApiClient):
    """One async session shared by all nine RAWG endpoint groups.

    Supply an API key explicitly or set RAWG_API_KEY. Use as an async
    context manager, or call await client.close() when you're done.
    """

    def __init__(self, api_key: Optional[str] = None, *, timeout: float = 30):
        if api_key is None:
            api_key = os.environ.get('RAWG_API_KEY')
        if not isinstance(api_key, str) or not api_key.strip():
            raise ApiKeyError('Pass a RAWG API key or set RAWG_API_KEY')
        if (isinstance(timeout, bool) or not isinstance(timeout, (int, float))
                or not math.isfinite(timeout) or timeout <= 0):
            raise ApiValueError('timeout must be a positive number of seconds')
        super().__init__(Configuration(api_key={'key': api_key.strip()}), timeout=timeout)
        self.games = GamesApi(self)
        self.creators = CreatorsApi(self)
        self.creator_roles = CreatorRolesApi(self)
        self.developers = DevelopersApi(self)
        self.genres = GenresApi(self)
        self.platforms = PlatformsApi(self)
        self.publishers = PublishersApi(self)
        self.stores = StoresApi(self)
        self.tags = TagsApi(self)

    async def game(self, id_or_slug: Union[int, str]) -> GameSingle:
        """Get details by numeric ID or URL slug. For display titles, use search()."""
        if isinstance(id_or_slug, int) and not isinstance(id_or_slug, bool):
            _positive_integer('id', id_or_slug)
        elif isinstance(id_or_slug, str) and id_or_slug.strip() not in ('', '.', '..'):
            id_or_slug = id_or_slug.strip()
        else:
            raise ApiValueError('Expected a game ID or slug')
        return await self.games.games_read(id=id_or_slug)

    async def search(self, title: str, *, page: int = 1, page_size: int = 20,
                     **filters) -> GamesList200Response:
        """Return one page of games matching a title and optional games_list filters."""
        if 'search' in filters:
            raise ApiValueError('Pass the title once, as the first argument to search()')
        _positive_integer('page', page)
        _positive_integer('page_size', page_size)
        return await self.games.games_list(search=_title(title), page=page, page_size=page_size,
                                           **dict(_filters(filters)))

    async def iter_games(self, search: Optional[str] = None, *, limit: int = 20,
                         page_size: int = 20, **filters) -> AsyncIterator[Game]:
        """Yield at most limit games, fetching another page only when needed.

        Leave search unset to browse by genre, platform, dates or other
        games_list filters. Pagination always starts at the first page.
        """
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
            raise ApiValueError('limit must be a non-negative integer')
        _positive_integer('page_size', page_size)
        if search is not None:
            search = _title(search)
        if 'page' in filters:
            raise ApiValueError('Use search() or games.games_list() to request a specific page')
        params = dict(_filters(filters))
        # Keep the same page size through the last request to preserve offsets.
        size = min(limit, page_size)
        number = 1
        while limit:
            page = await self.games.games_list(search=search, page=number, page_size=size, **params)
            if not page.results:
                break
            for game in page.results:
                yield game
                limit -= 1
                if not limit:
                    return
            # Never follow a server-supplied URL with the client's credentials.
            if not page.next:
                break
            number += 1
