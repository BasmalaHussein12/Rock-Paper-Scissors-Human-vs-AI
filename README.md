# Rock Paper Scissors: Human vs AI

### An Interactive Game Powered by Game Theory, Artificial Intelligence, and Computer Vision

<p align="center">
  <strong>Human Intelligence vs Artificial Intelligence</strong>
</p>

---

## Overview

**Rock Paper Scissors: Human vs AI** is an interactive Python-based game that explores the intersection of Artificial Intelligence, Game Theory, and Computer Vision.

The project aims to transform the traditional Rock Paper Scissors game into an intelligent human-computer interaction experience.

Players can compete against an AI opponent while exploring strategic decision-making, probability distributions, and competitive game theory concepts.

The project is being developed incrementally, starting with a functional game engine and a random AI baseline, followed by more advanced AI strategies and camera-based gesture recognition.

## Objectives

- Develop an interactive Human vs AI gaming experience.
- Apply Game Theory concepts to a practical problem.
- Implement different AI agents and compare their strategies.
- Explore Mixed Strategies and Nash Equilibrium.
- Integrate Computer Vision for real-time hand gesture recognition.
- Analyze AI performance through statistical experiments.

## Game Theory Foundation

Rock Paper Scissors is a two-player, zero-sum game.

The payoff is defined from the Human player's perspective:

| Human / AI | Rock | Paper | Scissors |
|---|---:|---:|---:|
| Rock | 0 | -1 | +1 |
| Paper | +1 | 0 | -1 |
| Scissors | -1 | +1 | 0 |

Where:

- +1: Human wins.
- -1: AI wins.
- 0: Draw.

### Mixed Strategy Nash Equilibrium

The theoretical Nash Equilibrium for the standard symmetric Rock Paper Scissors game is a uniform probability distribution:

\[
P(Rock)=P(Paper)=P(Scissors)=\frac{1}{3}
\]

This means that each action is selected with an equal probability.

The project includes a mathematical implementation of this equilibrium and an expected payoff calculator.

## AI Architecture

The project follows a modular AI architecture.

### 1. Random Agent

The baseline AI selects a move randomly from the available actions.

### 2. Adaptive Agent (Planned)

An agent that analyzes previous player moves and attempts to identify behavioral patterns.

### 3. Game Theory Agent (Planned)

An agent designed to use strategic probability distributions and Game Theory principles.

## Computer Vision (Planned)

The project aims to introduce camera-based interaction using:

- OpenCV for webcam access and image processing.
- MediaPipe for hand landmark detection.
- Hand gesture classification for Rock, Paper, and Scissors.

Players will be able to interact with the game using hand gestures instead of traditional buttons.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| Random | Baseline AI move selection |
| Game Theory | Strategic decision-making |
| OpenCV | Webcam processing (planned) |
| MediaPipe | Hand tracking (planned) |

## Project Structure

```text
Rock-Paper-Scissors-Human-vs-AI/
│
├── main.py
├── game_logic.py
├── ui.py
│
├── ai/
│   ├── __init__.py
│   └── random_agent.py
│
├── game_theory/
│   ├── __init__.py
│   ├── payoff_matrix.py
│   └── nash_equilibrium.py
│
├── tests/
│   ├── __init__.py
│   └── test_game_logic.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/BasmalaHussein12/Rock-Paper-Scissors-Human-vs-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd Rock-Paper-Scissors-Human-vs-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.venv\Scripts\activate
```

### 5. Run the Application

```bash
python main.py
```

**Note:** The current version uses Python's standard library and does not require additional pip packages. Tkinter must be available in the Python installation.

## Testing

Run the unit tests using:

```bash
python -m unittest discover -s tests -v
```

The tests cover:

- Human victory conditions.
- AI victory conditions.
- Draw conditions.
- Invalid player choices.
- Payoff calculations.

## Development Roadmap

- [x] Initial project architecture
- [x] Core game logic
- [x] Payoff matrix implementation
- [x] Random AI baseline
- [x] Basic graphical interface
- [x] Nash Equilibrium mathematical implementation
- [x] Unit tests for core game logic
- [ ] Adaptive AI agent
- [ ] Game Theory-based AI agent
- [ ] Best of 5 game mode
- [ ] Webcam integration using OpenCV
- [ ] Hand gesture recognition using MediaPipe
- [ ] AI performance evaluation
- [ ] Advanced gaming interface and animations

## Project Information

**Project Name:** Rock Paper Scissors: Human vs AI

**Developer:** Basmala Hussein

**Programming Language:** Python

**Project Focus:** Artificial Intelligence, Game Theory, and Computer Vision.

---

*This project is developed as an exploration of intelligent decision-making and human-computer interaction through a classic strategic game.*


---

**Basmala Hussein**  
*A Future Computer Vision Researcher*

Software Industry & Multimedia Student  
Faculty of Science, Alexandria University

[GitHub](https://github.com/BasmalaHussein12)