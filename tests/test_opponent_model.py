
import unittest

from opponent_model.memory import OpponentMemory
from opponent_model.frequency_model import FrequencyModel
from opponent_model.markov_model import MarkovModel

from ai.adaptive_agent import AdaptiveAgent
from ai.game_theory_agent import GameTheoryAgent


class TestOpponentMemory(unittest.TestCase):

    def test_memory_window(self):
        memory = OpponentMemory(window_size=3)

        for move in ["rock", "paper", "scissors", "rock"]:
            memory.add_move(move)

        self.assertEqual(
            memory.get_recent_moves(),
            ["paper", "scissors", "rock"]
        )

    def test_invalid_move(self):
        memory = OpponentMemory()

        with self.assertRaises(ValueError):
            memory.add_move("banana")

    def test_clear_memory(self):
        memory = OpponentMemory()
        memory.add_move("rock")
        memory.clear()

        self.assertEqual(len(memory), 0)


class TestFrequencyModel(unittest.TestCase):

    def test_probabilities_sum_to_one(self):
        model = FrequencyModel()
        probabilities = model.predict_proba(
            ["rock", "rock", "paper"]
        )

        self.assertAlmostEqual(
            sum(probabilities.values()), 1.0
        )

    def test_empty_history(self):
        model = FrequencyModel()
        probabilities = model.predict_proba([])

        for probability in probabilities.values():
            self.assertAlmostEqual(probability, 1 / 3)


class TestMarkovModel(unittest.TestCase):

    def test_empty_history(self):
        model = MarkovModel()
        probabilities = model.predict_proba([])

        self.assertAlmostEqual(
            sum(probabilities.values()), 1.0
        )

    def test_transition_prediction(self):
        model = MarkovModel()

        moves = [
            "paper", "rock",
            "paper", "rock",
            "paper", "scissors",
            "paper", "rock"
        ]

        probabilities = model.predict_proba(moves)

        self.assertAlmostEqual(
            sum(probabilities.values()), 1.0
        )

        self.assertGreater(
            probabilities["paper"],
            probabilities["rock"]
        )


class TestGameTheoryAgent(unittest.TestCase):

    def test_uniform_opponent(self):
        agent = GameTheoryAgent()

        probabilities = {
            "rock": 1 / 3,
            "paper": 1 / 3,
            "scissors": 1 / 3
        }

        self.assertEqual(
            len(agent.get_best_response(probabilities)), 3
        )

    def test_best_response(self):
        agent = GameTheoryAgent()

        probabilities = {
            "rock": 1.0,
            "paper": 0.0,
            "scissors": 0.0
        }

        self.assertEqual(
            agent.get_best_response(probabilities),
            ["paper"]
        )


class TestAdaptiveAgent(unittest.TestCase):

    def test_agent_returns_valid_move(self):
        agent = AdaptiveAgent()
        move = agent.choose_move()

        self.assertIn(
            move, ["rock", "paper", "scissors"]
        )

    def test_agent_learns_from_moves(self):
        agent = AdaptiveAgent()

        for move in ["rock", "rock", "rock", "paper"]:
            agent.observe_move(move)

        predictions = agent.predict_opponent()

        self.assertAlmostEqual(
            sum(predictions.values()), 1.0
        )

    def test_reset(self):
        agent = AdaptiveAgent()
        agent.observe_move("rock")
        agent.reset()

        self.assertEqual(len(agent.memory), 0)


if __name__ == "__main__":
    unittest.main()
