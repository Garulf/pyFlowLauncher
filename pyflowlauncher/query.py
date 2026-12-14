from __future__ import annotations

from .api import NotSupportedError
from .models.json_rpc import QueryPayload

V1_ONLY_SEARCH_MESSAGE = (
    "Query data requires Flow Launcher V2. Flow Launcher V1 sends only the "
    "search text, so declare \"python_v2\" in plugin.json to use it."
)


class Query(str):
    """The search text Flow sent, carrying the rest of the query data as attributes.

    Subclasses ``str`` so handlers written against the string-only API keep
    working. Flow Launcher V1 sends only the search text, so on V1 the extra
    attributes raise :class:`~pyflowlauncher.api.NotSupportedError` instead of
    silently returning something wrong.
    """

    _data: QueryPayload | None

    def __new__(cls, search: str = '', data: QueryPayload | None = None) -> Query:
        self = super().__new__(cls, search)
        self._data = data
        return self

    def _require_data(self) -> QueryPayload:
        if self._data is None:
            raise NotSupportedError(V1_ONLY_SEARCH_MESSAGE)
        return self._data

    @property
    def search(self) -> str:
        """The search text, which is also the string value itself."""
        return str(self)

    @property
    def action_keyword(self) -> str:
        """The action keyword the user typed, which may differ from the one in plugin.json."""
        return self._require_data().get('actionKeyword', '')

    @property
    def trimmed_query(self) -> str:
        """The query text including the action keyword, with whitespace trimmed."""
        return self._require_data().get('trimmedQuery', '')

    @property
    def original_query(self) -> str:
        """The query exactly as the user typed it, including the action keyword."""
        return self._require_data().get('originalQuery', '')

    @property
    def is_requery(self) -> bool:
        """Whether Flow forced this query to run again, for example after a refresh."""
        return self._require_data().get('isReQuery', False)

    @property
    def is_home_query(self) -> bool:
        """Whether this is the empty, home screen query."""
        return self._require_data().get('isHomeQuery', False)

    @property
    def search_terms(self) -> list[str]:
        """The search text split on whitespace, without the action keyword."""
        return list(self._require_data().get('searchTerms', []))
