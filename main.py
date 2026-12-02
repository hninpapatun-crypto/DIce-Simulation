import argparse

try:
    from .roller import DiceRoller, DiceSpec
    from .simulator import DiceSimulator
except ImportError:
    from roller import DiceRoller, DiceSpec
    from simulator import DiceSimulator


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Dice Roll & Probability Simulator")
    parser.add_argument(
        "dice",
        nargs="?",
        default="2d6",
        help="Dice notation (e.g., d6, 2d6, 4d20+2). Default: 2d6",
    )
    parser.add_argument(
        "-n",
        "--trials",
        type=int,
        default=10_000,
        help="Number of simulation trials. Default: 10000",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for reproducible results",
    )
    parser.add_argument(
        "--single",
        action="store_true",
        help="Perform a single roll instead of a batch simulation",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    spec = DiceSpec.parse(args.dice)
    roller = DiceRoller(seed=args.seed)

    if args.single:
        rolls, total = roller.roll_once(spec)
        print(f"Rolls: {rolls} | Modifier: {spec.modifier:+d} | Total: {total}")
        return

    simulator = DiceSimulator(roller=roller)
    result = simulator.run(spec=spec, trials=args.trials)
    print(result.format_report())


if __name__ == "__main__":
    main()
