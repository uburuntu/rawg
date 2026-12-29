"""Pages returned by the live API where Swagger 2.0 describes one item."""

import pprint


class _GamePage:
    attribute_map = {name: name for name in ('count', 'next', 'previous', 'results')}

    def __init_subclass__(cls):
        super().__init_subclass__()
        cls.openapi_types = {
            'count': 'int',
            'next': 'str',
            'previous': 'str',
            'results': 'list[{}]'.format(cls.item_type),
        }

    def __init__(self, count, results, next=None, previous=None):
        if count is None or not isinstance(results, list):
            raise ValueError('Expected a count and a list of game results')
        self.count = count
        self.results = results
        self.next = next
        self.previous = previous

    def to_dict(self, serialize=False):
        return {
            'count': self.count,
            'next': self.next,
            'previous': self.previous,
            'results': [entry.to_dict(serialize) for entry in self.results],
        }

    def to_str(self):
        return pprint.pformat(self.to_dict())

    def __repr__(self):
        return self.to_str()

    def __eq__(self, other):
        return type(self) is type(other) and self.to_dict() == other.to_dict()


class GamesAchievementsList200Response(_GamePage):
    """One page of achievements for a game."""

    item_type = 'ParentAchievement'


class GamesMoviesList200Response(_GamePage):
    """One page of game trailers."""

    item_type = 'Movie'


class GamesRedditList200Response(_GamePage):
    """One page of Reddit posts about a game."""

    item_type = 'Reddit'
