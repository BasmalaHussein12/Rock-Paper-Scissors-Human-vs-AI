
"""
Game Theory Agent.

Combines Nash equilibrium exploration
with exploitation of predicted opponent behavior.
"""

import random

from game_theory.payoff_matrix import CHOICES


class GameTheoryAgent:

    def __init__(self):
        self.name = "Game Theory AI"

    def get_best_response(self, opponent_probs):

        winning_moves = {
            "rock": "scissors",
            "paper": "rock",
            "scissors": "paper"
        }

        expected_payoffs = {}

        for ai_move in CHOICES:

            payoff = 0

            for human_move in CHOICES:

                if winning_moves[ai_move] == human_move:
                    payoff += opponent_probs[human_move]

                elif ai_move == human_move:
                    payoff += 0

                else:
                    payoff -= opponent_probs[human_move]

            expected_payoffs[ai_move] = payoff

        best_payoff = max(expected_payoffs.values())

        best_moves = [
            move
            for move in CHOICES
            if abs(expected_payoffs[move] - best_payoff) < 1e-9
        ]

        return best_moves

    def choose_move(self, opponent_probs=None, adaptation=0.0):

        if opponent_probs is None:
            opponent_probs = {
                move: 1 / len(CHOICES)
                for move in CHOICES
            }

        if set(opponent_probs) != set(CHOICES):
            raise ValueError("Invalid opponent probability keys.")

        if any(
            not isinstance(p, (int, float)) or p < 0
            for p in opponent_probs.values()
        ):
            raise ValueError("Probabilities must be non-negative.")

        total = sum(opponent_probs.values())

        if total <= 0:
            raise ValueError("Probability sum must be positive.")

        opponent_probs = {
            move: opponent_probs[move] / total
            for move in CHOICES
        }

        adaptation = max(0.0, min(0.75, adaptation))

        # Uniform Nash strategy
        uniform_probability = (1 - adaptation) / len(CHOICES)

        strategy = {
            move: uniform_probability
            for move in CHOICES
        }

        # Best response to the opponent model
        best_moves = self.get_best_response(opponent_probs)

        for move in best_moves:
            strategy[move] += adaptation / len(best_moves)

        # Sample from the mixed strategy
        return random.choices(
            CHOICES,
            weights=[strategy[move] for move in CHOICES],
            k=1
        )[0]
