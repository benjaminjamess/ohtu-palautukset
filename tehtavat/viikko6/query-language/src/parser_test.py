import pytest

from parser import parse
from player import Player


def test_parse_team_condition():
    matcher = parse("team = NYR")

    assert matcher.test(Player("Alexis Lafrenière", "NYR", 17, 28))
    assert not matcher.test(Player("David Pastrnak", "BOS", 43, 63))


def test_parse_numeric_conditions():
    player = Player("Alexis Lafrenière", "NYR", 17, 28)

    assert parse("goals >= 10").test(player)
    assert not parse("goals >= 18").test(player)
    assert parse("goals < 20").test(player)
    assert not parse("goals < 17").test(player)
    assert parse("points >= 45").test(player)


def test_parse_ignores_surrounding_whitespace():
    matcher = parse("  team   =  NYR   ")

    assert matcher.test(Player("Alexis Lafrenière", "NYR", 17, 28))


def test_not_negates_one_predicate_and_binds_tightly():
    nyr_player = Player("NYR player", "NYR", 17, 28)
    low_scoring_player = Player("Low scoring player", "BOS", 5, 5)
    high_scoring_player = Player("High scoring player", "BOS", 15, 5)

    matcher = parse("not team = NYR and goals >= 10")

    assert not matcher.test(nyr_player)
    assert not matcher.test(low_scoring_player)
    assert matcher.test(high_scoring_player)


def test_and_binds_more_tightly_than_or():
    matcher = parse("team = NYR or team = PHI and goals >= 10")

    assert matcher.test(Player("NYR low goals", "NYR", 1, 0))
    assert matcher.test(Player("PHI high goals", "PHI", 10, 0))
    assert not matcher.test(Player("PHI low goals", "PHI", 1, 0))
    assert not matcher.test(Player("BOS high goals", "BOS", 20, 0))


def test_parse_query_from_exercise_five():
    players = [
        Player("Alexis Lafrenière", "NYR", 17, 28),
        Player("Jonny Brodzinski", "NYR", 12, 7),
        Player("Adam Fox", "NYR", 10, 51),
        Player("Below range", "NYR", 9, 20),
        Player("At upper bound", "NYR", 20, 10),
        Player("Other team", "BOS", 17, 28),
    ]

    matcher = parse("team = NYR and goals >= 10 and goals < 20")
    matching_names = [player.name for player in players if matcher.test(player)]

    assert matching_names == [
        "Alexis Lafrenière",
        "Jonny Brodzinski",
        "Adam Fox",
    ]


def test_parse_or_query_from_exercise_six():
    players = [
        Player("Egor Zamula", "PHI", 3, 12),
        Player("Connor McDavid", "EDM", 26, 74),
        Player("Evan Bouchard", "EDM", 14, 53),
        Player("Rasmus Ristolainen", "PHI", 4, 15),
        Player("Nick Seeler", "PHI", 3, 17),
        Player("Leon Draisaitl", "EDM", 52, 54),
        Player("Cam York", "PHI", 4, 13),
        Player("Jamie Drysdale", "PHI", 7, 13),
        Player("Travis Sanheim", "PHI", 8, 22),
        Player("Philadelphia excluded", "PHI", 12, 14),
        Player("Edmonton excluded", "EDM", 10, 39),
        Player("Other team", "BOS", 1, 100),
    ]

    matcher = parse(
        "team = PHI and assists >= 10 and goals < 10 "
        "or team = EDM and points >= 50"
    )
    matching_names = [player.name for player in players if matcher.test(player)]

    assert matching_names == [
        "Egor Zamula",
        "Connor McDavid",
        "Evan Bouchard",
        "Rasmus Ristolainen",
        "Nick Seeler",
        "Leon Draisaitl",
        "Cam York",
        "Jamie Drysdale",
        "Travis Sanheim",
    ]


@pytest.mark.parametrize(
    "query",
    [
        "",
        "team =",
        "goals = 10",
        "goals <= 10",
        "and team = NYR",
        "team = NYR and",
        "(team = NYR)",
        "not",
        "not not team = NYR",
        "team = NYR or",
    ],
)
def test_parse_rejects_malformed_or_unsupported_queries(query):
    with pytest.raises(ValueError):
        parse(query)
