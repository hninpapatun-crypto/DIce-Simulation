from collections import Counter
from dataclasses import dataclass
import math
import statistics

try:
    from .roller import DiceRoller, DiceSpec
except ImportError:
    from roller import DiceRoller, DiceSpec


@dataclass
class SimulationResult:
    spec: DiceSpec
    trials: int
    totals: list[int]
    counts: Counter[int]

    @property
    def mean(self) -> float:
        return statistics.fmean(self.totals)

    @property
    def std_dev(self) -> float:
        return statistics.stdev(self.totals) if len(self.totals) > 1 else 0.0

    def probability_table(self) -> list[tuple[int, int, float]]:
        """Return sorted rows of (outcome, count, empirical_probability)."""
        rows: list[tuple[int, int, float]] = []
        for outcome in sorted(self.counts):
            freq = self.counts[outcome]
            prob = freq / self.trials
            rows.append((outcome, freq, prob))
        return rows

    def format_report(self, bar_width: int = 30) -> str:
        """Render a text summary and ASCII histogram of outcomes."""
        rows = self.probability_table()
        max_prob = max((prob for _, _, prob in rows), default=1.0)

        lines = [
            f"Simulation: {self.spec.count}d{self.spec.sides}"
            + (f"{self.spec.modifier:+d}" if self.spec.modifier else ""),
            f"Trials: {self.trials:,}",
            f"Empirical Mean: {self.mean:.4f} (Theoretical: {self.spec.theoretical_mean:.4f})",
            f"Empirical Std Dev: {self.std_dev:.4f} (Theoretical: {math.sqrt(self.spec.theoretical_variance):.4f})",
            "-" * 60,
            f"{'Total':>6} | {'Count':>9} | {'Prob':>7} | Distribution",
            "-" * 60,
        ]

        for outcome, freq, prob in rows:
            bar_len = round((prob / max_prob) * bar_width) if max_prob > 0 else 0
            bar = "#" * bar_len
            lines.append(f"{outcome:>6} | {freq:>9,} | {prob:>6.2%} | {bar}")

        return "\n".join(lines)


class DiceSimulator:
    """Executes repeated dice roll trials."""

    def __init__(self, roller: DiceRoller | None = None) -> None:
        self.roller = roller or DiceRoller()

    def run(self, spec: DiceSpec, trials: int = 10_000) -> SimulationResult:
        if trials < 1:
            raise ValueError("Trials must be at least 1.")

        totals: list[int] = []
        counts: Counter[int] = Counter()

        for _ in range(trials):
            _, total = self.roller.roll_once(spec)
            totals.append(total)
            counts[total] += 1

        return SimulationResult(
            spec=spec,
            trials=trials,
            totals=totals,
            counts=counts,
        )
