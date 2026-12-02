
from ai.adaptive_agent import AdaptiveAgent

from experiments.opponents import (
    RandomOpponent,
    RockBiasedOpponent,
    CyclicOpponent,
    ReactiveOpponent
)

from experiments.simulator import Simulator
from experiments.evaluation import evaluate


def main():

    opponents = {
        "Random": RandomOpponent(),
        "Rock Biased": RockBiasedOpponent(),
        "Cyclic": CyclicOpponent(),
        "Reactive": ReactiveOpponent()
    }

    for name, opponent in opponents.items():

        agent = AdaptiveAgent(memory_size=10)

        simulator = Simulator(
            agent=agent,
            opponent=opponent
        )

        results = simulator.run(rounds=1000)

        metrics = evaluate(results, 1000)

        print(f"\n{name} Opponent")
        print("-" * 30)
        print("Results:", results)
        print("Metrics:", metrics)


if __name__ == "__main__":
    main()
