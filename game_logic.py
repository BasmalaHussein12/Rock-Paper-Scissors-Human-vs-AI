
"""
Core Game Logic.

Handles move validation and winner determination.
"""

from game_theory.payoff_matrix import (
    CHOICES,
    PAYOFF_MATRIX
)


def get_payoff(human_choice, ai_choice):
    """
    Returns the Human player's payoff.
    """

    if human_choice not in CHOICES:
        raise ValueError("Invalid human choice!")

    if ai_choice not in CHOICES:
        raise ValueError("Invalid AI choice!")

    return PAYOFF_MATRIX[human_choice][ai_choice]


def determine_winner(human_choice, ai_choice):
    """
    Determines the winner of a round.
    """

    payoff = get_payoff(human_choice, ai_choice)

    if payoff == 1:
        return "human"

    elif payoff == -1:
        return "ai"

    return "draw"
