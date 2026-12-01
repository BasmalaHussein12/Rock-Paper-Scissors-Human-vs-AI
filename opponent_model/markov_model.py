
"""
First-Order Markov Opponent Model.

Predicts the next human move based on the
previous human move.
"""

from game_theory.payoff_matrix import CHOICES


class MarkovModel:

    def __init__(self, smoothing=1.0):
        if smoothing <= 0:
            raise ValueError("Smoothing must be positive.")

        self.smoothing = smoothing

    def predict_proba(self, moves):

        if not moves:
            return {
                move: 1 / len(CHOICES)
                for move in CHOICES
            }

        last_move = moves[-1]

        transitions = {
            move: 0
            for move in CHOICES
        }

        for i in range(len(moves) - 1):

            current_move = moves[i]
            next_move = moves[i + 1]

            if current_move == last_move:
                transitions[next_move] += 1

        total = sum(transitions.values())

        denominator = total + (
            self.smoothing * len(CHOICES)
        )

        return {
            move: (
                transitions[move] + self.smoothing
            ) / denominator
            for move in CHOICES
        }
