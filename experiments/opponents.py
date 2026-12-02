
"""
Synthetic Opponents for AI Evaluation.

These opponents simulate different human playing strategies.
"""

import random

from game_theory.payoff_matrix import CHOICES


class RandomOpponent:

    def choose_move(self, history=None):
        return random.choice(CHOICES)


class RockBiasedOpponent:

    def choose_move(self, history=None):
        return random.choices(
            CHOICES,
            weights=[0.7, 0.2, 0.1],
            k=1
        )[0]


class CyclicOpponent:

    def __init__(self):
        self.index = 0

    def choose_move(self, history=None):

        move = CHOICES[self.index]

        self.index = (self.index + 1) % len(CHOICES)

        return move


class ReactiveOpponent:

    def choose_move(self, history=None):

        if not history:
            return "rock"

        last_ai_move = history[-1]

        counter_moves = {
            "rock": "paper",
            "paper": "scissors",
            "scissors": "rock"
        }

        return counter_moves[last_ai_move]
