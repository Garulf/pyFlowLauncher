import pytest

from pyflowlauncher import Query
from pyflowlauncher.api import NotSupportedError

PAYLOAD = {
    'search': 'foo',
    'rawQuery': 'kj foo',
    'trimmedQuery': 'kj foo',
    'originalQuery': 'kj  foo ',
    'actionKeyword': 'kj',
    'isReQuery': True,
    'isHomeQuery': False,
    'searchTerms': ['foo', 'bar'],
}


def test_query_is_the_search_string():
    query = Query('foo')

    assert isinstance(query, str)
    assert query == 'foo'
    assert query.search == 'foo'
    assert query.strip() == 'foo'
    assert f'>{query}<' == '>foo<'


def test_query_reads_every_field_flow_sends():
    query = Query('foo', PAYLOAD)

    assert query.action_keyword == 'kj'
    assert query.trimmed_query == 'kj foo'
    assert query.original_query == 'kj  foo '
    assert query.is_requery is True
    assert query.is_home_query is False
    assert query.search_terms == ['foo', 'bar']


def test_query_defaults_for_omitted_fields():
    query = Query('foo', {'search': 'foo'})

    assert query.action_keyword == ''
    assert query.trimmed_query == ''
    assert query.search_terms == []
    assert query.is_requery is False


def test_search_terms_are_copied():
    query = Query('foo', PAYLOAD)
    query.search_terms.append('mutated')

    assert PAYLOAD['searchTerms'] == ['foo', 'bar']


@pytest.mark.parametrize('attribute', [
    'action_keyword',
    'trimmed_query',
    'original_query',
    'is_requery',
    'is_home_query',
    'search_terms',
])
def test_v2_only_attributes_raise_on_v1(attribute):
    """V1 sends only the search text, so the payload attributes cannot work."""
    with pytest.raises(NotSupportedError):
        getattr(Query('foo'), attribute)
