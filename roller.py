import random
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class DiceSpec:
    """Represents a dice roll expression like NdS+M."""

    count: int
    sides: int
    modifier: int = 0

    @classmethod
    def parse(cls, notation: str) -> "DiceSpec":
        """Parse strings such as 'd6', '2d6', '3d8+2', or '1d20-1'."""
        cleaned = notation.strip().lower().replace(" ", "")
        match = re.fullmatch(r"(?:(\d*)d)?(\d+)([+-]\d+)?", cleaned)
        if not match:
            raise ValueError(f"Invalid dice notation: '{notation}'")

        count_str, sides_str, mod_str = match.groups()
        count = int(count_str) if count_str else 1
        sides = int(sides_str)
        modifier = int(mod_str) if mod_str else 0

        if count < 1:
            raise ValueError("Dice count must be at least 1.")
        if sides < 2:
            raise ValueError("Dice must have at least 2 sides.")

        return cls(count=count, sides=sides, modifier=modifier)

    @property
    def theoretical_mean(self) -> float:
        return self.count * (self.sides + 1) / 2 + self.modifier

    @property
    def theoretical_variance(self) -> float:
        return self.count * ((self.sides**2 - 1) / 12)


class DiceRoller:
    """Rolls dice using a deterministic or unseeded RNG."""

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)

    def roll_once(self, spec: DiceSpec) -> tuple[list[int], int]:
        """Return (individual_rolls, total_with_modifier)."""
        rolls = [self._rng.randint(1, spec.sides) for _ in range(spec.count)]
        total = sum(rolls) + spec.modifier
        return rolls, total
