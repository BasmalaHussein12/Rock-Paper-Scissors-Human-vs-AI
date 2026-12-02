
"""
Evaluation Metrics for Adaptive RPS.
"""


def evaluate(results, total_rounds):

    if total_rounds <= 0:
        raise ValueError("Total rounds must be positive.")

    ai_wins = results["ai_wins"]
    opponent_wins = results["opponent_wins"]
    draws = results["draws"]

    win_rate = ai_wins / total_rounds

    expected_payoff = (
        ai_wins - opponent_wins
    ) / total_rounds

    draw_rate = draws / total_rounds

    return {
        "win_rate": win_rate,
        "draw_rate": draw_rate,
        "expected_payoff": expected_payoff
    }

