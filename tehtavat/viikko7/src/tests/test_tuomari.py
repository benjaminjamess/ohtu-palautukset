from unittest.mock import patch

import pytest

from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from tuomari import Tuomari


@pytest.mark.parametrize(
    "first_score, second_score, expected_winner",
    [
        (2, 0, None),
        (3, 1, "eka"),
        (3, 2, None),
        (1, 3, "toka"),
        (2, 3, None),
    ],
)
def test_winner_requires_three_wins_and_two_win_lead(
    first_score, second_score, expected_winner
):
    referee = Tuomari()
    referee.ekan_pisteet = first_score
    referee.tokan_pisteet = second_score

    assert referee.voittaja == expected_winner


def test_player_game_stops_when_winner_has_three_wins_and_two_win_lead():
    moves = ["k", "s", "k", "p", "k", "s", "k", "s"]
    game = KPSPelaajaVsPelaaja()

    with patch("builtins.input", side_effect=moves) as mocked_input:
        game.pelaa()

    assert mocked_input.call_count == len(moves)
