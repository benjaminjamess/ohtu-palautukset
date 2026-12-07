# Query language

The query language lets you describe player filters as strings. `parse()` returns a matcher that can be passed to `Statistics.matches()`.

```python
from parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

## Syntax

A query is one or more predicates combined with the lowercase operators `not`, `and`, and `or`.

| Predicate | Meaning |
| --- | --- |
| `team = NYR` | The player's team is NYR. |
| `goals >= 10` | The player's goals are at least 10. |
| `points < 20` | The player's points are fewer than 20. |

Numeric predicates accept an attribute name, `>=` or `<`, and an integer. Common attributes include `goals`, `assists`, and `points`. `points` is calculated from goals plus assists. Team predicates use `team = <identifier>`.

Precedence is `not`, then `and`, then `or`. `not` applies to one predicate only. Parentheses are not supported, so use the precedence rules to group conditions.

```text
team = NYR or team = PHI and goals >= 10
```

is interpreted as:

```text
team = NYR or (team = PHI and goals >= 10)
```

### Example: combine predicates with `and`

```python
matcher = parse("team = NYR and goals >= 10 and goals < 20")
```

This matches Alexis Lafrenière, Jonny Brodzinski, and Adam Fox in the exercise data.

### Example: combine alternatives with `or`

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

Since `and` binds more tightly than `or`, this selects the qualifying Philadelphia players or Edmonton players. In the exercise data, the result is Egor Zamula, Connor McDavid, Evan Bouchard, Rasmus Ristolainen, Nick Seeler, Leon Draisaitl, Cam York, Jamie Drysdale, and Travis Sanheim.

### Example: negate one predicate

```python
matcher = parse("not team = NYR and goals >= 10")
```

This matches players who are not on NYR and have at least 10 goals.

Malformed or unsupported query syntax raises `ValueError`. Attribute names are parsed as identifiers; an attribute that is not available on a player raises `AttributeError` when the matcher is tested.

## How parsing works

The parser uses recursive descent. Each level handles one operator precedence: the OR level parses AND expressions, the AND level parses optional negation, and negation parses a predicate.

```mermaid
flowchart TD
    OR["OR expression"] --> AND["AND expression"]
    AND --> NOT["Optional NOT"]
    NOT --> PRED["Predicate"]
    OR -->|"or, then another"| AND
    AND -->|"and, then another"| NOT
    NOT -->|"not"| PRED
```

The parser builds the existing matcher objects instead of implementing their matching logic. Predicate parsing uses `QueryBuilder`; conjunction and negation use the existing `And` and `Not` matchers, while alternatives are built with `QueryBuilder.one_of()`.

```mermaid
flowchart LR
    TEXT["Query string"] --> TOK["_tokenize"]
    TOK --> PARSE["_Parser"]
    PARSE -->|"predicates"| QB["QueryBuilder"]
    PARSE -->|"and / not"| MATCHERS["And / Not"]
    PARSE -->|"or"| ONEOF["QueryBuilder.one_of"]
    QB --> TREE["Matcher tree"]
    MATCHERS --> TREE
    ONEOF --> TREE
    TREE --> STATS["Statistics.matches"]
    STATS --> TEST["matcher.test(player)"]
```

`_tokenize()` recognizes identifiers, integers, and operators. `_Parser` then parses predicates and combines them according to precedence. `parse()` returns the built matcher; `Statistics.matches()` applies it to each player.

Run the unit tests from this project directory with:

```sh
uv sync
uv run pytest
```
