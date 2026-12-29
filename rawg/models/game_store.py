"""The store relationship embedded in a game, distinct from /games/{id}/stores."""

import pprint


class GameStore:
    """One store listing. A game summary can omit the listing ID and URL."""

    openapi_types = {'id': 'int', 'url': 'str', 'store': 'Store'}
    attribute_map = {'id': 'id', 'url': 'url', 'store': 'store'}

    def __init__(self, id=None, url=None, store=None):
        self.id = id
        self.url = url
        self.store = store

    def to_dict(self, serialize=False):
        return {
            'id': self.id,
            'url': self.url,
            'store': self.store.to_dict(serialize) if self.store is not None else None,
        }

    def to_str(self):
        return pprint.pformat(self.to_dict())

    def __repr__(self):
        return self.to_str()

    def __eq__(self, other):
        return type(self) is type(other) and self.to_dict() == other.to_dict()
