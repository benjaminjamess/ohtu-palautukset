"""Score tennis games"""


class TennisGame:
    """Track points and calculate points"""

    def __init__(self, player1_name, player2_name):
        """Game for two players"""
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1score = 0
        self.player2score = 0

    def won_point(self, player_name):
        """Add point for player"""
        if player_name == "player1":
            self.player1score = self.player1score + 1
        else:
            self.player2score = self.player2score + 1

    def get_tied_score(self):
        """Return text when players are tied"""
        if self.player1score == 0:
            return "Love-All"
        if self.player1score == 1:
            return "Fifteen-All"
        if self.player1score == 2:
            return "Thirty-All"
        return "Deuce"

    def endgame(self):
        """Has player reached 4 points?"""
        return self.player1score >= 4 or self.player2score >= 4

    def get_advantage_or_winner(self):
        """Return the advantage or winner text for an endgame"""
        score_difference = self.player1score - self.player2score

        if score_difference == 1:
            return "Advantage player1"
        if score_difference == -1:
            return "Advantage player2"
        if score_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def get_score_name(self, current_score):
        """Convert point count to its score name"""
        if current_score == 0:
            return "Love"
        if current_score == 1:
            return "Fifteen"
        if current_score == 2:
            return "Thirty"
        return "Forty"

    def get_regular_score(self):
        """Score text for game before endgame"""
        player1_score_name = self.get_score_name(self.player1score)
        player2_score_name = self.get_score_name(self.player2score)
        return f"{player1_score_name}-{player2_score_name}"

    def get_score(self):
        """Return tennis score as text"""
        if self.player1score == self.player2score:
            return self.get_tied_score()
        if self.endgame():
            return self.get_advantage_or_winner()
        return self.get_regular_score()
