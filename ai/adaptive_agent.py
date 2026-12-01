
"""
Adaptive AI Agent.

Combines bounded opponent memory, frequency prediction,
Markov prediction, and game-theoretic decision making.
"""

from opponent_model.memory import OpponentMemory
from opponent_model.frequency_model import FrequencyModel
from opponent_model.markov_model import MarkovModel

from ai.game_theory_agent import GameTheoryAgent


class AdaptiveAgent:

    def __init__(self, memory_size=10):

        self.name = "Mind Reader AI"

        self.memory = OpponentMemory(
            window_size=memory_size
        )

        self.frequency_model = FrequencyModel()
        self.markov_model = MarkovModel()

        self.game_theory_agent = GameTheoryAgent()

    def observe_move(self, human_move):
        """
        Update memory after a round has finished.
        """

        self.memory.add_move(human_move)

    def predict_opponent(self):
        """
        Combine frequency and Markov predictions.
        """

        moves = self.memory.get_recent_moves()

        frequency_probs = (
            self.frequency_model.predict_proba(moves)
        )

        # Not enough history for useful transitions yet
        if len(moves) < 3:
            return frequency_probs

        markov_probs = (
            self.markov_model.predict_proba(moves)
        )

        combined_probs = {}

        for move in frequency_probs:

            combined_probs[move] = (
                0.4 * frequency_probs[move]
                + 0.6 * markov_probs[move]
            )

        return combined_probs

    def calculate_confidence(self, probabilities):
        """
        Estimate confidence using sample size
        and how concentrated the prediction is.
        """

        if len(self.memory) == 0:
            return 0.0

        max_probability = max(probabilities.values())

        sample_factor = min(
            1.0,
            len(self.memory) / self.memory.window_size
        )

        predictability = max(
            0.0,
            (max_probability - 1 / 3) / (2 / 3)
        )

        confidence = sample_factor * predictability

        return min(0.75, confidence)

    def choose_move(self):
        """
        Choose a move before observing the current human move.
        """

        opponent_probs = self.predict_opponent()

        confidence = self.calculate_confidence(
            opponent_probs
        )

        return self.game_theory_agent.choose_move(
            opponent_probs=opponent_probs,
            adaptation=confidence
        )

    def reset(self):
        """Reset session memory."""

        self.memory.clear()
