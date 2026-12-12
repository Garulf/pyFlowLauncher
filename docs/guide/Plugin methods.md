# Triggering Plugin methods

Flow Launcher can call custom methods created by your plugin as well. To do so simply register the method with your plugin.

You can register any function by using the `on_method` decorator or by using the `add_method` method from `Plugin`.

## Returning results

Methods decorated with `@plugin.on_method` support several return styles — the framework normalizes all of them automatically:

```py
from pyflowlauncher import Query

# yield a single result
@plugin.on_method
def query(query: Query):
    yield Result(title="Hello!")

# yield multiple results
@plugin.on_method
def query(query: Query):
    for item in data:
        yield Result(title=item)

# return a list of results
@plugin.on_method
def query(query: Query):
    return [Result(title="a"), Result(title="b")]

# return a single result
@plugin.on_method
def query(query: Query):
    return Result(title="Hello!")
```

## The query argument

On Flow Launcher V2 the handler receives a `Query`, a `str` subclass that also carries the rest of the data Flow sent with the request:

| attribute | description |
| --- | --- |
| `action_keyword` | the action keyword the user actually used, including one they customised. Empty for global plugins |
| `trimmed_query` | the query text including the action keyword, with whitespace trimmed |
| `original_query` | the query exactly as typed, including the action keyword |
| `is_requery` | `True` when Flow forced the query to run again, for example after a refresh |
| `is_home_query` | `True` for the empty, home screen query |
| `search_terms` | the search text split on whitespace, without the action keyword |

Handlers that only use the argument as a string need no changes, since `Query` is a `str`:

```py
# existing handler, unchanged
@plugin.on_method
def query(query: str):
    return [Result(title=f"looking for {query}")]
```

Annotate the argument as `Query` when you read the data below:

```py
from pyflowlauncher import Query

@plugin.on_method
def query(query: Query):
    result = Result(title="Reload")
    return [result.add_action(reload, [query.action_keyword])]

@plugin.on_method
def reload(action_keyword: str):
    return api.change_query(action_keyword + " ", requery=True)
```

!!! note
    Flow Launcher V1 sends only the search text, so a handler there gets a `Query` that still behaves as a string but raises `NotSupportedError` when one of these attributes is read. The action keyword in `plugin.json` is only a default, and users can change it, so it is not a substitute.

## Example 1

```py
--8<-- "docs/examples/guide/plugin_methods/example1.py"
```

Alternatively you can register and add the Method to a Result in one line by using the `action` method.

## Example 2

```py
--8<-- "docs/examples/guide/plugin_methods/example2.py"
```
