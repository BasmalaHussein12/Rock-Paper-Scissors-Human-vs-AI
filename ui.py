
"""
Smart RPS - User Interface
"""

import tkinter as tk

from ai.random_agent import RandomAgent
from game_logic import determine_winner


class SmartRPSApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Rock Paper Scissors - Human vs AI")
        self.root.geometry("750x550")
        self.root.configure(bg="#111827")
        self.root.resizable(False, False)

        # Game components
        self.ai = RandomAgent()

        # Scoreboard
        self.human_score = 0
        self.ai_score = 0
        self.draws = 0

        self.create_widgets()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="ROCK PAPER SCISSORS",
            font=("Arial", 25, "bold"),
            fg="#A78BFA",
            bg="#111827"
        )
        title.pack(pady=25)

        subtitle = tk.Label(
            self.root,
            text="HUMAN VS AI",
            font=("Arial", 13),
            fg="#22D3EE",
            bg="#111827"
        )
        subtitle.pack()

        self.score_label = tk.Label(
            self.root,
            text="HUMAN: 0     |     AI: 0     |     DRAWS: 0",
            font=("Arial", 15, "bold"),
            fg="white",
            bg="#111827"
        )
        self.score_label.pack(pady=30)

        self.result_label = tk.Label(
            self.root,
            text="Choose your move!",
            font=("Arial", 18, "bold"),
            fg="#F9FAFB",
            bg="#111827"
        )
        self.result_label.pack(pady=20)

        self.moves_label = tk.Label(
            self.root,
            text="You: -       AI: -",
            font=("Arial", 14),
            fg="#CBD5E1",
            bg="#111827"
        )
        self.moves_label.pack(pady=15)

        buttons_frame = tk.Frame(
            self.root,
            bg="#111827"
        )
        buttons_frame.pack(pady=30)

        moves = [
            ("ROCK", "rock"),
            ("PAPER", "paper"),
            ("SCISSORS", "scissors")
        ]

        for label, move in moves:

            button = tk.Button(
                buttons_frame,
                text=label,
                font=("Arial", 12, "bold"),
                bg="#4338CA",
                fg="white",
                activebackground="#6366F1",
                activeforeground="white",
                width=12,
                pady=12,
                cursor="hand2",
                command=lambda m=move: self.play_round(m)
            )

            button.pack(side=tk.LEFT, padx=10)

        reset_button = tk.Button(
            self.root,
            text="RESET GAME",
            font=("Arial", 11, "bold"),
            bg="#BE123C",
            fg="white",
            width=15,
            pady=8,
            command=self.reset_game
        )

        reset_button.pack(pady=15)

        self.status_label = tk.Label(
            self.root,
            text="Ready to play?",
            font=("Arial", 10),
            fg="#94A3B8",
            bg="#111827"
        )
        self.status_label.pack(pady=10)

    def play_round(self, human_choice):

        ai_choice = self.ai.choose_move()

        winner = determine_winner(
            human_choice,
            ai_choice
        )

        self.moves_label.config(
            text=f"You: {human_choice.upper()}    |    AI: {ai_choice.upper()}"
        )

        if winner == "human":

            self.human_score += 1

            self.result_label.config(
                text="YOU WIN!",
                fg="#22C55E"
            )

        elif winner == "ai":

            self.ai_score += 1

            self.result_label.config(
                text="AI WINS!",
                fg="#F43F5E"
            )

        else:

            self.draws += 1

            self.result_label.config(
                text="IT'S A DRAW!",
                fg="#FACC15"
            )

        self.update_scoreboard()

    def update_scoreboard(self):

        self.score_label.config(
            text=(
                f"HUMAN: {self.human_score}     |     "
                f"AI: {self.ai_score}     |     "
                f"DRAWS: {self.draws}"
            )
        )

    def reset_game(self):

        self.human_score = 0
        self.ai_score = 0
        self.draws = 0

        self.update_scoreboard()

        self.result_label.config(
            text="Choose your move!",
            fg="white"
        )

        self.moves_label.config(
            text="You: -       AI: -"
        )


