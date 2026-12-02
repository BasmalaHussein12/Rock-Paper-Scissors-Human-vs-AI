
"""
Simulation Engine.

Runs repeated games between an adaptive AI
and synthetic opponents.
"""

from ai.adaptive_agent import AdaptiveAgent
from game_logic import determine_winner


class Simulator:

    def __init__(self, agent, opponent):

        self.agent = agent
        self.opponent = opponent

        self.ai_history = []
        self.human_history = []

        self.results = {
            "ai_wins": 0,
            "opponent_wins": 0,
            "draws": 0
        }

    def run(self, rounds=100):

        self.agent.reset()

        self.ai_history.clear()
        self.human_history.clear()

        self.results = {
            "ai_wins": 0,
            "opponent_wins": 0,
            "draws": 0
        }

        for _ in range(rounds):

            # AI chooses before observing current opponent move
            ai_move = self.agent.choose_move()

            opponent_move = self.opponent.choose_move(
                self.ai_history
            )

            winner = determine_winner(
                opponent_move,
                ai_move
            )

            if winner == "ai":
                self.results["ai_wins"] += 1

            elif winner == "human":
                self.results["opponent_wins"] += 1

            else:
                self.results["draws"] += 1

            # Update memory only after the round
            self.agent.observe_move(opponent_move)

            self.ai_history.append(ai_move)
            self.human_history.append(opponent_move)

        return self.results
