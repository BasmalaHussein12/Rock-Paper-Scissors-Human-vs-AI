
"""
Frequency-Based Opponent Model.

Estimates the probability of each human move
based on the frequency of previous moves.
"""

from game_theory.payoff_matrix import CHOICES


class FrequencyModel:

    def __init__(self, smoothing=1.0):
        if smoothing <= 0:
            raise ValueError("Smoothing must be positive.")

        self.smoothing = smoothing

    def predict_proba(self, moves):

        counts = {
            move: moves.count(move)
            for move in CHOICES
        }

        total = len(moves)
        denominator = total + (self.smoothing * len(CHOICES))

        probabilities = {}

        for move in CHOICES:
            probabilities[move] = (
                counts[move] + self.smoothing
            ) / denominator

        return probabilities
