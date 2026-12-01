
"""
Random AI Agent.

Selects one of the available moves
with equal probability.
"""

import random

from game_theory.payoff_matrix import CHOICES


class RandomAgent:

    def __init__(self):
        self.name = "Random AI"

    def choose_move(self):
        """
        Randomly selects a move.
        """

        return random.choice(CHOICES)
