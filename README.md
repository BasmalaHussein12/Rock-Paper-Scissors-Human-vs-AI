# Mind Reader: Adaptive Rock-Paper-Scissors

### A Computer Vision and Intelligent Decision-Making Project

**Mind Reader** is a Human vs AI Rock-Paper-Scissors game that explores how an intelligent agent can model an opponent's behavior, predict future actions, and make adaptive decisions under uncertainty.

The project combines real-time hand gesture recognition using Computer Vision with bounded-memory opponent modeling and game-theoretic decision-making.

Rather than building a computer that simply plays randomly, the goal is to investigate whether an AI agent can recognize behavioral patterns, adapt its strategy, and remain robust against unpredictable opponents.

---

## 1. Project Evolution

The project evolved through three main stages, each introducing a new level of intelligence and interaction.

### Phase 1 — Interactive Game and Random AI

The project initially started as a simple Rock-Paper-Scissors game.

- Users selected Rock, Paper, or Scissors through a graphical interface.
- The computer selected its move randomly.
- The game determined the winner and maintained the score.

The initial AI used a uniform random strategy:

[
P(Rock)=P(Paper)=P(Scissors)=\frac{1}{3}
]

This implementation became the **Random Baseline**, which serves as a reference point for evaluating more advanced agents.

### Phase 2 — Computer Vision and Hand Gesture Recognition

The next step was to replace manual input with real-time hand gesture recognition.

The system uses:

- **OpenCV:** Captures webcam frames and handles real-time video processing.
- **MediaPipe:** Detects the hand and extracts its 21 landmarks.
- **Gesture Classification:** Uses landmark positions to classify hand gestures into Rock, Paper, or Scissors.

This introduced a Computer Vision component, allowing users to interact with the game naturally through hand movements.

The vision system and the decision-making system are designed as separate components: the gesture detector identifies the human move, while the AI agent handles strategic decisions.

### Phase 3 — Adaptive Intelligent Agent

The most important evolution was moving beyond random decision-making.

The project introduced an adaptive agent that attempts to understand the opponent's behavior using historical observations.

Instead of simply remembering previous moves, the agent uses those observations to estimate behavioral patterns and select its next action.

This stage introduces:

- Bounded-memory opponent modeling.
- Frequency-based probability estimation.
- Markov-based transition modeling.
- Game-theoretic decision-making.
- Adaptive strategy selection.

The project therefore evolved from a simple interactive game into an experimental environment for studying intelligent decision-making.

---

## 2. Research Motivation

Human players do not always behave randomly.

They may:

- Prefer certain moves.
- Repeat recognizable patterns.
- Change their strategy over time.
- React to the AI's previous actions.

A purely random agent does not attempt to understand these behaviors.

However, an agent that always exploits an observed pattern can become predictable itself.

This creates an interesting decision-making problem:

**How can an AI agent exploit predictable opponent behavior while maintaining robustness against unpredictable strategies?**

The project investigates this problem through bounded-memory opponent modeling and game-theoretic adaptation.

---

## 3. Research Question

> Can bounded-memory opponent modeling improve an AI agent's performance against non-uniform human strategies while maintaining robustness against unpredictable opponents?

This question focuses on two main objectives:

1. **Adaptability:** Can the agent improve its performance against opponents with recognizable behavioral patterns?
2. **Robustness:** Can it avoid becoming excessively predictable or exploitable when facing random or changing strategies?

### Research Objectives

- Develop an intelligent agent that models opponent behavior using recent observations.
- Investigate the effectiveness of frequency-based and Markov-based prediction.
- Apply game-theoretic principles to balance exploitation and randomization.
- Evaluate the effect of bounded memory on adaptation.
- Compare the adaptive agent against simpler baseline strategies.
- Study the agent's limitations against reactive and unpredictable opponents.

---

## 4. System Architecture

The system is organized into independent components:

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
              Gesture Detection
                       |
                       v
              Human Move (R/P/S)
                       |
                       v
              Game Environment
                       |
                       |
       +---------------+----------------+
       |                                |
       v                                v
  Human Move                       AI Agent
                                        |
                                        v
                                 Opponent Memory
                                        |
                                        v
                                Opponent Modeling
                                  /           \
                                 v             v
                          Frequency Model  Markov Model
                                 \             /
                                  v           v
                               Move Prediction
                                        |
                                        v
                              Game-Theoretic
                              Decision Making
                                        |
                                        v
                                  AI Action
                                        |
                                        v
                                Game Evaluation
                                        |
                                        v
                                Memory Update
```

**Important design principle:** The AI must select its move before observing the opponent's current move. The current human move is only used to evaluate the round and update the model for future decisions.

This prevents information leakage and ensures that the agent is actually predicting rather than reacting to information it has already observed.

---

## 5. Intelligent Agent Design

The adaptive agent follows a perception–modeling–decision–action workflow.

### 5.1 Bounded Opponent Memory

The agent stores a limited number of recent opponent moves.

The current implementation uses a configurable sliding window, with a default size of 10 moves.

A bounded-memory approach allows the agent to focus on recent behavior instead of relying indefinitely on old observations.

This is particularly relevant when an opponent changes their strategy over time.

### 5.2 Frequency Model

The Frequency Model estimates the overall distribution of the opponent's moves.

For example:

| Move     | Observed Count |
| -------- | -------------: |
| Rock     |              6 |
| Paper    |              3 |
| Scissors |              1 |

The model uses Laplace smoothing to avoid assigning zero probability to unseen moves:

[
\hat P(m)=
\frac{count(m)+\alpha}
{N+3\alpha}
]

Where:

- (count(m)) is the number of occurrences of move (m).
- (N) is the total number of observed moves.
- (\alpha) is the smoothing parameter.

### 5.3 Markov Model

The Markov Model estimates the probability of the next move based on the most recent move.

It uses first-order transition probabilities:

[
\hat P(j\mid i)=
\frac{N\_{ij}+\alpha}
{\sum_k N\_{ik}+3\alpha}
]

Where (N\_{ij}) represents the number of observed transitions from move (i) to move (j).

This allows the agent to model sequential patterns rather than relying only on overall move frequencies.

### 5.4 Combined Prediction

The current implementation combines the two models:

0.4P\_{frequency}
+
0.6P\_{Markov}
]

For histories shorter than three moves, the agent currently relies on the Frequency Model.

The combination weights are initial heuristic choices and should be evaluated experimentally rather than treated as universally optimal.

### 5.5 Game-Theoretic Decision Making

After estimating the opponent's move distribution, the agent chooses an action using a game-theoretic strategy.

A purely exploitative strategy can become predictable. Therefore, the current implementation combines a uniform mixed strategy with a best response:

[
p\_{AI}=(1-\alpha)U+\alpha B
]

Where:

- (U) is the uniform strategy, assigning probability (1/3) to each move.
- (B) represents the best-response strategy against the estimated opponent distribution.
- (\alpha) controls the degree of adaptation.

The current adaptation parameter is based on a heuristic confidence estimate that considers sample size and probability concentration.

It is not yet a statistically calibrated measure of prediction reliability.

---

## 6. Experimental Evaluation

To evaluate the agent independently of human interaction, the project includes a simulation environment with different opponent strategies.

### Simulated Opponents

| Opponent             | Behavior                                             |
| -------------------- | ---------------------------------------------------- |
| Random Opponent      | Selects moves uniformly at random.                   |
| Rock-Biased Opponent | Prefers Rock with a probability of 70%.              |
| Cyclic Opponent      | Repeats Rock → Paper → Scissors.                     |
| Reactive Opponent    | Selects a move that counters the AI's previous move. |

These opponents represent different behavioral patterns and allow the agent to be evaluated under controlled conditions.

### Evaluation Metrics

| Metric              | Purpose                                                        |
| ------------------- | -------------------------------------------------------------- |
| Win Rate            | Measures the percentage of rounds won by the AI.               |
| Draw Rate           | Measures the frequency of draws.                               |
| Expected Payoff     | Measures the average game payoff from the AI's perspective.    |
| Prediction Accuracy | Measures how often the predicted opponent move is correct.     |
| Adaptation Speed    | Measures how quickly the agent responds to behavioral changes. |
| Memory Efficiency   | Investigates the effect of memory size on performance.         |

### Preliminary Experimental Results

The following are preliminary results from 1,000-round simulation runs.

**Cyclic Opponent**

| Outcome       | Count |
| ------------- | ----: |
| AI Wins       |   535 |
| Opponent Wins |   242 |
| Draws         |   223 |

- Win Rate: 53.5%
- Draw Rate: 22.3%
- Expected Payoff: +0.293

**Reactive Opponent**

| Outcome       | Count |
| ------------- | ----: |
| AI Wins       |   336 |
| Opponent Wins |   348 |
| Draws         |   316 |

- Win Rate: 33.6%
- Draw Rate: 31.6%
- Expected Payoff: -0.012

### Initial Interpretation

The preliminary results suggest that the current agent performs better against a predictable cyclic strategy than against a reactive opponent.

This highlights an important limitation: recognizing historical patterns does not necessarily guarantee success against an opponent that adapts to the agent's previous actions.

These results are exploratory, not conclusive. Further experiments with repeated trials, controlled random seeds, and baseline comparisons are required before making general performance claims.

### Important Game-Theoretic Consideration

In standard Rock-Paper-Scissors, the uniform mixed strategy is a Nash equilibrium.

Against a truly uniform random opponent, no strategy can guarantee a positive expected payoff over repeated independent rounds.

Therefore, the goal is not to guarantee that the adaptive agent always wins, but to investigate whether it can exploit non-uniform behavior without sacrificing robustness against unpredictable opponents.

---

## 7. Current Implementation Status

| Component                              | Status                                        |
| -------------------------------------- | --------------------------------------------- |
| Interactive Game UI                    | Implemented                                   |
| Random AI Baseline                     | Implemented                                   |
| Webcam Input                           | Implemented                                   |
| MediaPipe Hand Tracking                | Implemented                                   |
| Basic Gesture Classification           | Implemented                                   |
| Bounded Opponent Memory                | Implemented                                   |
| Frequency Model                        | Implemented                                   |
| Markov Model                           | Implemented                                   |
| Game-Theoretic Agent                   | Implemented                                   |
| Adaptive Agent                         | Implemented                                   |
| Opponent Simulation                    | Implemented                                   |
| Preliminary Evaluation                 | Implemented                                   |
| Unit Tests                             | 12 tests passed in the last recorded test run |
| Full Adaptive Agent–Camera Integration | In progress                                   |
| Repeated Statistical Experiments       | Planned                                       |

The project currently has separate working components for computer vision, adaptive decision-making, and simulation. Full integration and end-to-end validation remain important next steps.

---

## 8. Limitations

The current implementation has several limitations:

- The gesture classifier uses simple landmark-position heuristics and may be sensitive to hand orientation and camera conditions.
- The opponent models rely on a relatively small history window.
- The Markov model captures only first-order transitions.
- The prediction combination weights are heuristic.
- The adaptation confidence is not statistically calibrated.
- Preliminary simulation results do not yet establish general performance.
- Synthetic opponents cannot fully represent the diversity of human behavior.

Separating gesture recognition errors from strategic prediction errors is also essential when evaluating the complete system.

---

## 9. Future Work

The project can be extended in several directions.

### Experimental Improvements

- Compare the adaptive agent against Random and simpler adaptive baselines.
- Repeat experiments across multiple random seeds.
- Investigate different memory window sizes.
- Measure prediction accuracy and adaptation speed.
- Evaluate performance after sudden opponent strategy changes.
- Report confidence intervals and statistical uncertainty.

### Advanced Opponent Modeling

- Detect changes in opponent behavior using change-point detection.
- Explore higher-order Markov models.
- Investigate online learning methods.
- Compare statistical models with neural-network-based opponent modeling.

### Computer Vision Improvements

- Improve gesture classification using more robust landmark geometry.
- Evaluate recognition accuracy using labeled test samples.
- Build a gesture-recognition confusion matrix.
- Improve real-time interaction and visual feedback.

### Advanced Decision Making

- Investigate Expectimax for probabilistic opponent models.
- Explore finite-horizon repeated-game formulations.
- Study the relationship between exploitation, randomization, and strategic robustness.

### Research Documentation

- Develop a reproducible experimental protocol.
- Document methodology, assumptions, and limitations.
- Analyze results and compare alternative approaches.
- Prepare a research report based on experimental evidence.

---

## 10. Technologies

- Python
- OpenCV
- MediaPipe
- NumPy
- Matplotlib
- Probability and Statistics
- Markov Models
- Game Theory
- Object-Oriented Programming
- Unit Testing
- Git and GitHub

---

## 11. Project Structure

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
├── camera_game.py
├── camera_handler.py
├── gesture_detector.py
├── game_logic.py
├── main.py
├── ui.py
├── run_experiment.py
└── README.md
```

---

## 12. Running the Project

Run the interactive game:

```bash
python main.py
```

Run the simulation experiments:

```bash
python run_experiment.py
```

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

Make sure the required dependencies are installed and the MediaPipe hand-landmarker model asset is available in the project directory.

---

## 13. The Bigger Picture

The project began with a simple question:

**How can I make a computer play Rock-Paper-Scissors?**

It evolved into:

**How can a computer recognize human hand gestures?**

And eventually became a more challenging question:

**How can an intelligent agent learn from an opponent's behavior and make adaptive decisions under uncertainty?**

The game is not the final research objective. It is an experimental environment for investigating opponent modeling, probabilistic prediction, and intelligent decision-making.

The broader goal is to understand how an agent can learn from limited observations, respond to changing behavior, and balance exploitation with strategic robustness.

---

## Author

**Basmala Hussein**

*Aspiring Applied AI Researcher*

Software Industry & Multimedia Student
Faculty of Science, Alexandria University

[GitHub](https://github.com/BasmalaHussein12)
<<<<<<< HEAD
=======

---

*Built with curiosity, experimentation, and a passion for Computer Vision and Intelligent Systems.*
>>>>>>> dddf61eb1ab4fecdf49efe36665b935a0018b2e9
