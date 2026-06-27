"""Theory layer adapted from PCE boundary-selection logic.

The source document is about phi constraint extremality. This module does not
claim that agent systems select phi. It translates the mechanism:

candidate -> boundary -> reduction/degree -> locking resistance -> invariant
-> negative controls -> downgrade/falsification.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any


class BoundaryMechanismClass(str, Enum):
    STRONG = "mechanism-strong"
    WEAK = "mechanism-weak"
    ALTERNATIVE = "mechanism-alternative"
    NULL = "mechanism-null"
    REJECTED = "mechanism-rejected"


@dataclass(frozen=True)
class BoundaryMechanism:
    """Mechanistic evidence for an agent boundary-selection claim."""

    boundary: str = ""
    transition: str = ""
    reduction: str = ""
    degree_class: str = ""
    commensurability: str = ""
    lock_resistance: str = ""
    recursion: str = ""
    selected_invariant: str = ""
    surrogate_prediction: str = ""

    @classmethod
    def from_raw(cls, raw: Any) -> "BoundaryMechanism":
        if raw is None:
            return cls()
        if not isinstance(raw, dict):
            raise TypeError("mechanism must be a JSON object")
        return cls(
            boundary=_clean(raw.get("boundary")),
            transition=_clean(raw.get("transition")),
            reduction=_clean(raw.get("reduction")),
            degree_class=_clean(raw.get("degree_class")),
            commensurability=_clean(raw.get("commensurability")),
            lock_resistance=_clean(raw.get("lock_resistance")),
            recursion=_clean(raw.get("recursion")),
            selected_invariant=_clean(raw.get("selected_invariant")),
            surrogate_prediction=_clean(raw.get("surrogate_prediction")),
        )

    @property
    def completeness(self) -> float:
        fields = (
            self.boundary,
            self.transition,
            self.reduction,
            self.degree_class,
            self.commensurability,
            self.lock_resistance,
            self.recursion,
            self.selected_invariant,
            self.surrogate_prediction,
        )
        return sum(bool(field) for field in fields) / len(fields)

    @property
    def missing_fields(self) -> tuple[str, ...]:
        missing: list[str] = []
        for field_name in (
            "boundary",
            "transition",
            "reduction",
            "degree_class",
            "commensurability",
            "lock_resistance",
            "recursion",
            "selected_invariant",
            "surrogate_prediction",
        ):
            if not getattr(self, field_name):
                missing.append(field_name)
        return tuple(missing)


@dataclass(frozen=True)
class TheoryResult:
    mechanism_class: BoundaryMechanismClass
    mechanism_score: float
    reasons: tuple[str, ...]
    missing_fields: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "mechanism_class": self.mechanism_class.value,
            "mechanism_score": self.mechanism_score,
            "reasons": list(self.reasons),
            "missing_fields": list(self.missing_fields),
        }


def evaluate_mechanism(mechanism: BoundaryMechanism) -> TheoryResult:
    """Classify whether the submitted mechanism is theory-bearing."""

    score = round(mechanism.completeness, 3)
    missing = mechanism.missing_fields
    reasons: list[str] = []

    if not mechanism.boundary:
        return TheoryResult(
            BoundaryMechanismClass.REJECTED,
            score,
            ("No boundary-selection surface is identified.",),
            missing,
        )

    if not mechanism.reduction and not mechanism.selected_invariant:
        return TheoryResult(
            BoundaryMechanismClass.NULL,
            score,
            ("A boundary is present, but no reduction or selected invariant is identified.",),
            missing,
        )

    degree = mechanism.degree_class.lower()
    invariant = mechanism.selected_invariant.lower()
    lock_resistance_present = bool(mechanism.lock_resistance and mechanism.commensurability)
    surrogate_present = bool(mechanism.surrogate_prediction)

    if any(token in degree for token in ("alternative", "higher", "cubic", "nonlinear", "multi")):
        reasons.append("Mechanism points to a valid non-primary agent pattern rather than the promoted invariant.")
        return TheoryResult(BoundaryMechanismClass.ALTERNATIVE, score, tuple(reasons), missing)

    if score == 1.0 and lock_resistance_present and surrogate_present:
        reasons.append("Boundary, reduction, coordination degree, lock resistance, invariant, and surrogate prediction are explicit.")
        return TheoryResult(BoundaryMechanismClass.STRONG, score, tuple(reasons), missing)

    if invariant and score >= 0.6:
        reasons.append("A selected behavior is identified, but the locking-resistance or surrogate layer is incomplete.")
        return TheoryResult(BoundaryMechanismClass.WEAK, score, tuple(reasons), missing)

    reasons.append("The mechanism is partially specified but does not justify promotion.")
    return TheoryResult(BoundaryMechanismClass.NULL, score, tuple(reasons), missing)


def _clean(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()

