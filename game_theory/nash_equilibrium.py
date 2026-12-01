
"""
Mixed Strategy Nash Equilibrium
for Rock Paper Scissors.
"""

from game_theory.payoff_matrix import CHOICES, PAYOFF_MATRIX


def get_nash_equilibrium():
    """
    Returns the equilibrium probability
    distribution for Rock Paper Scissors.
    """

    probability = 1 / len(CHOICES)

    return {
        choice: probability
        for choice in CHOICES
    }


def calculate_expected_payoff(human_strategy, ai_strategy):
    """
    Calculates the expected payoff for the Human.

    Both strategies are dictionaries containing
    probabilities for rock, paper, and scissors.
    """

    for strategy in (human_strategy, ai_strategy):

        if set(strategy) != set(CHOICES):
            raise ValueError("Strategy must contain all choices.")

        if any(p < 0 or p > 1 for p in strategy.values()):
            raise ValueError("Probabilities must be between 0 and 1.")

        if not abs(sum(strategy.values()) - 1.0) < 1e-9:
            raise ValueError("Probabilities must sum to 1.")

    expected_payoff = 0

    for human_choice in CHOICES:
        for ai_choice in CHOICES:

            probability = (
                human_strategy[human_choice]
                * ai_strategy[ai_choice]
            )

            payoff = PAYOFF_MATRIX[human_choice][ai_choice]

            expected_payoff += probability * payoff

    return expected_payoff
