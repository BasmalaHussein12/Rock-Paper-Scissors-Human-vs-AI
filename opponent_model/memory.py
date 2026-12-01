
"""
Opponent Memory.

Stores the most recent human moves using a bounded window.
Old moves are automatically discarded.
"""

from collections import deque

from game_theory.payoff_matrix import CHOICES


class OpponentMemory:

    def __init__(self, window_size=10):
        if window_size < 1:
            raise ValueError("Window size must be at least 1.")

        self.window_size = window_size
        self.moves = deque(maxlen=window_size)

    def add_move(self, move):
        """Store one valid human move."""

        if move not in CHOICES:
            raise ValueError(f"Invalid move: {move}")

        self.moves.append(move)

    def get_recent_moves(self):
        """Return stored moves from oldest to newest."""

        return list(self.moves)

    def get_last_move(self):
        """Return the latest move, or None if memory is empty."""

        if not self.moves:
            return None

        return self.moves[-1]

    def get_counts(self):
        """Count how often each move appears in memory."""

        return {
            move: self.moves.count(move)
            for move in CHOICES
        }

    def clear(self):
        """Clear the current session memory."""

        self.moves.clear()

    def __len__(self):
        return len(self.moves)
