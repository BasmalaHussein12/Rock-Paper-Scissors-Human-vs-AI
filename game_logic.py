
# NASH ARENA
# Core Game Logic

CHOICES = ["rock", "paper", "scissors"]

# Payoff Matrix
# +1 = Human wins
# -1 = AI wins
#  0 = Draw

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


def determine_winner(human_choice, ai_choice):

    # Validate choices
    if human_choice not in CHOICES:
        raise ValueError("Invalid human choice!")

    if ai_choice not in CHOICES:
        raise ValueError("Invalid AI choice!")

    # Get the payoff
    payoff = PAYOFF_MATRIX[human_choice][ai_choice]

    if payoff == 1:
        return "human"

    elif payoff == -1:
        return "ai"

    else:
        return "draw"


def get_payoff(human_choice, ai_choice):

    if human_choice not in CHOICES or ai_choice not in CHOICES:
        raise ValueError("Invalid choice!")

    return PAYOFF_MATRIX[human_choice][ai_choice]
