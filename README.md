# Mind Reader: Adaptive Rock-Paper-Scissors

### A Computer Vision and Intelligent Decision-Making Project

**Mind Reader** is a Human-vs-AI Rock-Paper-Scissors game that combines computer vision, opponent modeling, probability, and game theory.

The project explores how an AI agent can recognize human hand gestures, analyze a player's recent behavior, predict future moves, and adapt its strategy accordingly.

What started as a simple mouse-controlled game gradually evolved into a computer vision application and an experimental framework for studying adaptive decision-making.

---

## Table of Contents

- [Project Evolution](#project-evolution)
- [Research Motivation](#research-motivation)
- [Research Question](#research-question)
- [Project Objectives](#project-objectives)
- [System Architecture](#system-architecture)
- [Computer Vision Pipeline](#computer-vision-pipeline)
- [Adaptive AI Design](#adaptive-ai-design)
- [Game Theory](#game-theory)
- [Experimental Evaluation](#experimental-evaluation)
- [Preliminary Results](#preliminary-results)
- [Limitations](#limitations)
- [Future Work](#future-work)
- [Technologies](#technologies)
- [Project Structure](#project-structure)
- [Installation and Usage](#installation-and-usage)
- [Author](#author)

---

## Project Evolution

The project evolved through three main stages, moving from a traditional mouse-controlled game to a computer vision-based interaction system and finally to experimental AI evaluation.

### 1. Initial Game Interface

The first version implemented the classic Rock-Paper-Scissors game using a graphical user interface. Players selected their moves using the mouse, while the AI opponent made its decisions programmatically.

![Initial Game UI](assets/screenshots/01-initial-ui.png)

### 2. Computer Vision: Hand Gesture Recognition

The next stage introduced real-time hand tracking using **OpenCV** and **MediaPipe**.

Instead of clicking buttons, players could interact with the game using hand gestures captured through a webcam.

#### 2.1 Paper Detection

![Paper Gesture Detection](assets/screenshots/02.1-paper-detection.png)

#### 2.2 Rock Detection

![Rock Gesture Detection](assets/screenshots/02.2-rock-detection.png)

#### 2.3 Scissors Detection

![Scissors Gesture Detection](assets/screenshots/02.3-scissors-detection.png)

### 3. AI Experimental Evaluation

The final stage introduced a simulation framework to evaluate the Adaptive AI against different opponent strategies.

The agent was tested against four simulated opponents:

- Uniform Random
- Rock-Biased
- Cyclic
- Reactive

![AI Experimental Results](assets/screenshots/03-ai-experimental-results.png)

These experiments provide an initial evaluation of the agent's ability to exploit predictable behavior while highlighting the challenges of maintaining performance against unpredictable or reactive opponents.

---

## Research Motivation

Rock-Paper-Scissors is a simple game with an interesting mathematical foundation.

Although the rules are straightforward, playing optimally requires strategic unpredictability. A player who follows recognizable patterns may become exploitable, while an agent that adapts too aggressively may itself become predictable.

This project uses the game as a small experimental environment to explore:

- Opponent modeling.
- Short-term behavioral patterns.
- Probabilistic prediction.
- Adaptive decision-making.
- Game-theoretic strategy.

The objective is not simply to build an AI that wins more rounds, but to investigate how an agent can learn from limited observations and make decisions under uncertainty.

## Research Question

**Can bounded-memory opponent modeling improve an AI agent's performance against non-uniform human strategies while maintaining robustness against unpredictable opponents?**

## Project Objectives

1. Build a real-time hand gesture recognition system.
2. Develop a bounded-memory mechanism for storing recent player moves.
3. Estimate opponent behavior using frequency and transition-based models.
4. Integrate probabilistic predictions with game-theoretic decision-making.
5. Evaluate the agent against different simulated opponent strategies.
6. Compare performance using measurable experimental metrics.

---

## System Architecture

The project is organized into independent components to separate visual recognition, game logic, opponent modeling, and AI decision-making.

```text
                 HUMAN PLAYER
                      |
                      v
                Webcam Input
                      |
                      v
              OpenCV + MediaPipe
                      |
                      v
              Gesture Recognition
                      |
                      v
                Game Logic
                      |
                      v
              Adaptive AI Agent
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Memory     Frequency     Markov
                   Model        Model
          |           |           |
          +-----------+-----------+
                      |
                      v
             Opponent Prediction
                      |
                      v
               Game Theory
                      |
                      v
                AI Decision
                      |
                      v
               Game Outcome
                      |
                      v
              Update Memory
```

---

## Computer Vision Pipeline

The visual interaction system uses **OpenCV** and **MediaPipe Hand Landmarker**.

### 1. Webcam Capture

OpenCV captures real-time frames from the webcam.

### 2. Hand Landmark Detection

MediaPipe detects 21 hand landmarks, representing important points such as fingertips and finger joints.

### 3. Gesture Classification

The current implementation uses landmark positions to identify finger extension patterns.

The recognized gestures are:

| Gesture | Classification |
|---|---|
| Closed fist | Rock |
| Open palm | Paper |
| Index and middle fingers extended | Scissors |

Other hand configurations are classified as unknown.

### 4. Game Interaction

The recognized gesture is passed to the game logic, allowing the player to interact without a mouse or keyboard selection.

---

## Adaptive AI Design

The AI agent uses a bounded-memory opponent model to analyze the player's recent moves.

### 1. Bounded Opponent Memory

The agent stores only the most recent 10 moves using a fixed-size queue.

This allows it to focus on recent behavior rather than relying indefinitely on old observations.

The memory is session-based and is cleared when the agent is reset.

### 2. Frequency Model

The frequency model estimates how often the opponent chooses each move.

It uses Laplace smoothing to avoid assigning zero probability to moves that have not appeared in the observed history.

\[
P(m)=\frac{count(m)+\alpha}{N+3\alpha}
\]

Where:

- \(m\): Rock, Paper, or Scissors.
- \(count(m)\): Number of occurrences of move \(m\).
- \(N\): Total number of observed moves.
- \(\alpha\): Smoothing parameter.

### 3. Markov Model

The Markov model estimates the probability of the opponent's next move based on their most recent move.

It analyzes transitions between consecutive moves.

\[
P(j\mid i)=
\frac{N_{ij}+\alpha}
{\sum_k N_{ik}+3\alpha}
\]

Where:

- \(i\): Previous move.
- \(j\): Predicted next move.
- \(N_{ij}\): Number of observed transitions from \(i\) to \(j\).

### 4. Combined Prediction

The agent combines the frequency and Markov predictions:

\[
P_{combined}=0.4P_{frequency}+0.6P_{Markov}
\]

The frequency model captures general tendencies, while the Markov model captures short-term sequential patterns.

For histories shorter than three moves, the current implementation relies on the frequency model.

### 5. Adaptive Decision-Making

The agent estimates a heuristic confidence score based on the concentration of predicted probabilities and the number of observations.

It then uses this score to control how strongly it exploits the estimated opponent behavior.

The implementation blends a uniform strategy with a best response to the predicted opponent distribution:

\[
p_{AI}=(1-\lambda)U+\lambda B
\]

Where:

- \(U\): Uniform strategy.
- \(B\): Best-response strategy.
- \(\lambda\): Adaptive exploitation factor.

The exploitation factor is capped at 0.75 to preserve some strategic randomness.

**Important:** The confidence score is currently a heuristic, not a statistically calibrated probability that the prediction is correct.

---

## Game Theory

Rock-Paper-Scissors is a classic example of a zero-sum game.

Each player has three possible actions:

- Rock
- Paper
- Scissors

The payoff matrix from the human player's perspective is:

| Human / AI | Rock | Paper | Scissors |
|---|---:|---:|---:|
| Rock | 0 | -1 | +1 |
| Paper | +1 | 0 | -1 |
| Scissors | -1 | +1 | 0 |

The game has a mixed-strategy Nash equilibrium in which each action is selected with probability:

\[
P(Rock)=P(Paper)=P(Scissors)=\frac{1}{3}
\]

A perfectly unpredictable opponent cannot be consistently exploited by a strategy based only on past observations.

Therefore, the agent attempts to exploit detectable behavioral biases while retaining a degree of unpredictability.

---

## Experimental Evaluation

A simulation framework was developed to evaluate the Adaptive Agent independently of the webcam interface.

This separation makes it possible to study the decision-making system without introducing errors from hand gesture recognition.

### Simulated Opponents

| Opponent | Strategy |
|---|---|
| Uniform Random | Selects each move with equal probability. |
| Rock-Biased | Selects Rock more frequently than other moves. |
| Cyclic | Repeats Rock → Paper → Scissors. |
| Reactive | Selects a move that counters the AI's previous move. |

### Evaluation Metrics

**Win Rate**

\[
WinRate=\frac{AI\ Wins}{Total\ Rounds}
\]

**Draw Rate**

\[
DrawRate=\frac{Draws}{Total\ Rounds}
\]

**Expected Payoff**

\[
E=\frac{AI\ Wins-Opponent\ Wins}{Total\ Rounds}
\]

Expected payoff measures the average advantage of the AI per round:

- Positive: AI has an advantage.
- Negative: Opponent has an advantage.
- Zero: Equal wins and losses on average.

---

## Preliminary Results

The Adaptive Agent was evaluated over 1,000 rounds against each simulated opponent.

| Opponent | AI Wins | Opponent Wins | Draws | Win Rate | Expected Payoff |
|---|---:|---:|---:|---:|---:|
| Uniform Random | 328 | 359 | 313 | 32.8% | -0.031 |
| Rock-Biased | 448 | 255 | 297 | 44.8% | +0.193 |
| Cyclic | 515 | 238 | 247 | 51.5% | +0.277 |
| Reactive | 306 | 378 | 316 | 30.6% | -0.072 |

### Initial Observations

- **Uniform Random:** The results are relatively close to equilibrium behavior, although a single 1,000-round run may deviate from the theoretical expectation.
- **Rock-Biased:** The agent achieved a positive expected payoff, suggesting that it can exploit a non-uniform opponent.
- **Cyclic:** The agent achieved its strongest result against the predictable cyclic strategy.
- **Reactive:** The negative expected payoff indicates that the current approach struggles against an opponent that responds to the AI's previous actions.

These are preliminary results from individual simulation runs, not statistically conclusive evidence of general performance.

Further experiments should use repeated trials, controlled random seeds, and comparisons against baseline agents.

---

## Limitations

The current implementation has several limitations:

- Gesture classification relies on simple landmark-position rules.
- Hand orientation and camera conditions can affect recognition accuracy.
- The opponent model uses a short history window.
- The Markov model considers only one previous move.
- The adaptive confidence score is heuristic.
- The current experimental results are based on individual runs.
- The Adaptive Agent has not yet been comprehensively compared against all baseline agents.

---

## Future Work

Planned improvements include:

1. Improve gesture recognition using more robust landmark geometry.
2. Evaluate gesture classification independently using labeled test samples and a confusion matrix.
3. Compare the Adaptive Agent with Random, Frequency-Based, and Markov-Based baseline agents.
4. Perform repeated experiments with multiple random seeds.
5. Investigate different memory window sizes.
6. Explore alternative opponent-modeling techniques.
7. Study strategies for balancing exploitation and robustness.
8. Investigate more advanced sequential decision-making methods.

---

## Technologies

- **Python** — Core implementation.
- **OpenCV** — Webcam capture and image processing.
- **MediaPipe** — Hand landmark detection.
- **NumPy** — Numerical operations.
- **Mathematics & Probability** — Opponent behavior estimation.
- **Game Theory** — Strategic decision-making.
- **Unittest** — Unit testing.

---

## Project Structure

```text
Rock-Paper-Scissors-Human-vs-AI/
│
├── ai/
│   ├── adaptive_agent.py
│   ├── game_theory_agent.py
│   └── random_agent.py
│
├── game_theory/
│   ├── nash_equilibrium.py
│   └── payoff_matrix.py
│
├── opponent_model/
│   ├── memory.py
│   ├── frequency_model.py
│   └── markov_model.py
│
├── experiments/
│   ├── opponents.py
│   ├── simulator.py
│   └── evaluation.py
│
├── tests/
│   ├── test_game_logic.py
│   └── test_opponent_model.py
│
├── assets/
│   └── screenshots/
│
├── camera_game.py
├── camera_handler.py
├── gesture_detector.py
├── game_logic.py
├── main.py
├── run_experiment.py
├── ui.py
├── hand_landmarker.task
└── README.md
```

---

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/BasmalaHussein12/Rock-Paper-Scissors-Human-vs-AI.git
cd Rock-Paper-Scissors-Human-vs-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install opencv-python mediapipe numpy
```

### 4. Run the Game

```bash
python main.py
```

### 5. Run AI Experiments

```bash
python run_experiment.py
```

### 6. Run Tests

```bash
python -m unittest discover -s tests -v
```

---

## Author

**Basmala Hussein**

Aspiring Applied AI Researcher

Software Industry & Multimedia Student  

Faculty of Science, Alexandria University

[GitHub Profile](https://github.com/BasmalaHussein12)

---

*From a simple game to an exploration of computer vision, probabilistic reasoning, and adaptive intelligence.*