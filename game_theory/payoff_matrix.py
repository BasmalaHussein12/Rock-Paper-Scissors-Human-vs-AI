
"""
Payoff Matrix for Rock Paper Scissors.

The values represent the Human player's payoff:
+1 = Human wins
-1 = AI wins
 0 = Draw
"""

CHOICES = ("rock", "paper", "scissors")

PAYOFF_MATRIX = {
    "rock": {
        "rock": 0,
        "paper": -1,
        "scissors": 1
    },

    "paper": {
        "rock": 1,
        "paper": 0,
        "scissors": -1
    },

    "scissors": {
        "rock": -1,
        "paper": 1,
        "scissors": 0
    }
}
