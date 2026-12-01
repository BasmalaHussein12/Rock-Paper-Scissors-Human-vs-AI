# Mind Reader: Adaptive Rock Paper Scissors

### A Computer Vision-Based Human–AI Game with Opponent Modeling and Game-Theoretic Adaptation

**Mind Reader** is an interactive Rock Paper Scissors project that combines Computer Vision, Artificial Intelligence, and Game Theory.

The project started as a webcam-based hand gesture game and gradually evolved into an adaptive AI system that analyzes player behavior, learns from previous moves, and adjusts its strategy.

The main objective is to investigate whether bounded-memory opponent modeling can improve an AI agent's performance against players with predictable strategies while maintaining robustness against unpredictable opponents.

---

## Development Journey

The project was developed incrementally through three main stages.

### Phase 1 — Interactive Game Interface

The first stage focused on building the game experience.

- Created the Rock Paper Scissors game logic.
- Implemented human-versus-AI gameplay.
- Added score tracking for both players.
- Added round results and game controls.
- Implemented a Random AI Agent as the initial opponent.

The goal was to establish a working game before introducing Computer Vision and more advanced AI strategies.

### Phase 2 — Computer Vision and Hand Gesture Recognition

The second stage introduced real-time interaction through the webcam.

**Technologies:**
- OpenCV
- MediaPipe Hand Landmarker

The system uses MediaPipe to detect 21 hand landmarks and analyzes finger positions to classify three gestures:

- Rock
- Paper
- Scissors

OpenCV handles webcam input and displays the detected hand landmarks and game interface.

This stage transformed the project from a keyboard-based game into a vision-based human–AI interaction system.

### Phase 3 — Adaptive AI and Opponent Modeling

The third stage focuses on making the AI more intelligent.

Instead of relying only on random decisions, the agent maintains a temporary memory of the player's recent moves and uses statistical and sequential models to estimate future behavior.

#### 1. Bounded Opponent Memory

Implemented using Python's `deque`.

- Stores the latest 10 player moves by default.
- Automatically removes older moves when the memory window is full.
- Maintains session-only memory.

#### 2. Frequency-Based Prediction

Analyzes the frequency of the player's previous moves.

Uses Laplace smoothing to avoid assigning zero probability to unseen moves.

\[
P(m)=\frac{count(m)+\alpha}{N+3\alpha}
\]

#### 3. Markov Chain Model

Uses a first-order Markov model to estimate the next move based on the player's previous move.

\[
P(X_{t+1}=j\mid X_t=i)
\]

This allows the agent to identify recurring sequential patterns rather than relying only on overall move frequency.

#### 4. Game-Theoretic Decision Making

The Game Theory Agent combines:

- Nash equilibrium-based exploration.
- Best-response exploitation.
- Randomized strategy selection.

The hybrid strategy is:

\[
p_{AI}=(1-\alpha)U+\alpha B
\]

Where:

- \(U\) represents the uniform Nash equilibrium strategy.
- \(B\) represents the best response to the estimated opponent distribution.
- \(\alpha\) controls the degree of adaptation.

#### 5. Adaptive Agent

The Adaptive Agent coordinates the memory, prediction models, and Game Theory Agent.

Its workflow:

1. Retrieve recent player moves.
2. Generate frequency-based predictions.
3. Generate Markov-based predictions.
4. Combine the predictions.
5. Estimate prediction confidence.
6. Select an AI move using the hybrid strategy.
7. Update memory after the round is completed.

The AI selects its move before observing the current opponent move to prevent information leakage.

---

## System Architecture

```text
Human Player
     |
     v
Webcam Input
     |
     v
OpenCV + MediaPipe
     |
     v
Hand Gesture Recognition
     |
     v
Game Logic
     |
     v
Opponent Memory
     |
     +----------------------+
     |                      |
     v                      v
Frequency Model        Markov Model
     |                      |
     +----------+-----------+
                |
                v
       Adaptive Agent
                |
                v
       Game Theory Agent
                |
                v
       AI Move Selection
                |
                v
       Game Outcome
                |
                v
       Memory Update
```

---

## Experimental Evaluation

To evaluate the adaptive strategy independently of webcam recognition, a simulation environment was developed.

The simulation allows the AI to play against different synthetic opponents.

### Synthetic Opponents

| Opponent | Strategy |
|---|---|
| Random Opponent | Selects moves uniformly at random |
| Rock-Biased Opponent | Prefers Rock |
| Cyclic Opponent | Repeats Rock → Paper → Scissors |
| Reactive Opponent | Selects a counter to the AI's previous move |

### Evaluation Metrics

- **Win Rate:** Percentage of rounds won by the AI.
- **Draw Rate:** Percentage of tied rounds.
- **Expected Payoff:** Average game-theoretic reward per round.

\[
E=\frac{W_{AI}-W_{Opponent}}{N}
\]

Where \(N\) is the total number of rounds.

### Preliminary Experimental Results

Initial simulation results over 1,000 rounds:

| Opponent | AI Wins | Opponent Wins | Draws | Win Rate | Expected Payoff |
|---|---:|---:|---:|---:|---:|
| Cyclic | 535 | 242 | 223 | 53.5% | +0.293 |
| Reactive | 336 | 348 | 316 | 33.6% | -0.012 |

**Initial observations:**

- The Adaptive Agent achieved a positive expected payoff against the cyclic opponent.
- Performance against the reactive opponent was close to an even expected payoff.
- Different opponent strategies require different adaptation behavior.

These are preliminary single-run results, not final statistical conclusions. Further experiments with multiple random seeds, baseline comparisons, and uncertainty estimates are required.

---

## Testing

The project includes unit tests for the AI components.

Current test coverage includes:

- Opponent Memory
- Frequency Model
- Markov Model
- Game Theory Agent
- Adaptive Agent

Run the tests using:

```bash
python -m unittest discover -s tests -v
```

**Current result: 12 tests passed.**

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
│   ├── payoff_matrix.py
│   └── nash_equilibrium.py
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
├── camera_game.py
├── camera_handler.py
├── gesture_detector.py
├── game_logic.py
├── main.py
├── ui.py
├── run_experiment.py
├── hand_landmarker.task
└── README.md
```

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Object-Oriented Programming
- Probability and Statistics
- Markov Chains
- Game Theory
- Unit Testing

---

## Research Direction

**Research Question:**

Can bounded-memory opponent modeling improve an AI agent's performance against non-uniform human strategies while maintaining robustness against unpredictable opponents?

Potential future investigations include:

- Comparing different memory window sizes.
- Comparing frequency-based and Markov-based prediction.
- Evaluating different hybrid strategy configurations.
- Comparing Adaptive Agent performance against Random Agent baselines.
- Measuring adaptation speed and prediction accuracy.
- Testing robustness against changing opponent strategies.

The long-term goal is to turn an interactive game into a small experimental platform for studying adaptive decision-making in repeated competitive environments.

---

## Future Improvements

- Integrate the Adaptive Agent into the real-time webcam game.
- Improve hand gesture classification under different hand orientations.
- Add real-time prediction and confidence visualization.
- Introduce additional opponent models.
- Run repeated experiments and statistical comparisons.
- Investigate more advanced sequential prediction methods.

---

## Author

**Basmala Hussein**

A Future Computer Vision Researcher

Software Industry & Multimedia Student  
Faculty of Science, Alexandria University

[GitHub](https://github.com/BasmalaHussein12)

---

*Built with curiosity, experimentation, and a passion for Computer Vision and Intelligent Systems.*

**Basmala Hussein**  
*A Future Computer Vision Researcher*

Software Industry & Multimedia Student  
Faculty of Science, Alexandria University

[GitHub](https://github.com/BasmalaHussein12)