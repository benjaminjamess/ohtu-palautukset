import re

from matchers import And, Not, QueryBuilder


_TOKEN_PATTERN = re.compile(r">=|=|<|[A-Za-z_][A-Za-z0-9_]*|-?\d+")
_RESERVED_WORDS = {"and", "or", "not"}


def _tokenize(query):
    tokens = []
    position = 0

    while position < len(query):
        while position < len(query) and query[position].isspace():
            position += 1

        if position == len(query):
            break

        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            raise ValueError(f"Unexpected character at position {position}")

        tokens.append(match.group())
        position = match.end()

    return tokens


class _Parser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")

        matcher = self._parse_or().build()
        if self._position < len(self._tokens):
            raise ValueError(f"Unexpected token {self._tokens[self._position]!r}")

        return matcher

    def _parse_or(self):
        queries = [self._parse_and()]
        while self._accept("or"):
            queries.append(self._parse_and())

        if len(queries) == 1:
            return queries[0]

        return QueryBuilder().one_of(*queries)

    def _parse_and(self):
        queries = [self._parse_not()]
        while self._accept("and"):
            queries.append(self._parse_not())

        if len(queries) == 1:
            return queries[0]

        return QueryBuilder(
            lambda: And(*(query.build() for query in queries))
        )

    def _parse_not(self):
        if self._accept("not"):
            query = self._parse_predicate()
            return QueryBuilder(lambda: Not(query.build()))

        return self._parse_predicate()

    def _parse_predicate(self):
        attribute = self._expect_identifier()

        if attribute == "team":
            self._expect("=")
            return QueryBuilder().plays_in(self._expect_identifier())

        operator = self._next_token()
        value = self._next_token()
        if not value.lstrip("-").isdigit():
            raise ValueError(f"Expected an integer, got {value!r}")

        if operator == ">=":
            return QueryBuilder().has_at_least(int(value), attribute)
        if operator == "<":
            return QueryBuilder().has_fewer_than(int(value), attribute)

        raise ValueError(f"Unsupported operator {operator!r}")

    def _expect_identifier(self):
        token = self._next_token()
        if not token[0].isalpha() and token[0] != "_":
            raise ValueError(f"Expected an identifier, got {token!r}")
        if token in _RESERVED_WORDS:
            raise ValueError(f"Expected an identifier, got {token!r}")
        return token

    def _expect(self, expected):
        token = self._next_token()
        if token != expected:
            raise ValueError(f"Expected {expected!r}, got {token!r}")

    def _accept(self, expected):
        if (
            self._position < len(self._tokens)
            and self._tokens[self._position] == expected
        ):
            self._position += 1
            return True
        return False

    def _next_token(self):
        if self._position >= len(self._tokens):
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        self._position += 1
        return token


def parse(query):
    return _Parser(_tokenize(query)).parse()
