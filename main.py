
from game_logic import determine_winner, get_payoff

# Test cases

tests = [
    ("rock", "scissors"),
    ("paper", "rock"),
    ("scissors", "paper"),
    ("rock", "rock"),
    ("paper", "scissors")
]

for human, ai in tests:

    winner = determine_winner(human, ai)
    payoff = get_payoff(human, ai)

    print("------------------------")
    print("Human:", human)
    print("AI:", ai)
    print("Winner:", winner)
    print("Payoff:", payoff)
