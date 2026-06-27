"""Core data models for agent-boundary-gate."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from agent_boundary_gate.theory import BoundaryMechanism, TheoryResult


class ObservableKey(str, Enum):
    """The ten evidence observables adapted from PCE-style scoring."""

    BOUNDARY = "B"
    ACTION_TRACE = "A"
    GENERALIZATION_SCOPE = "G"
    CONSTRAINTS = "C"
    DEVIATION_RESISTANCE = "D"
    REPLAYABILITY = "R"
    STATUS_CLASS = "S"
    VALIDATION = "V"
    FALSIFICATION = "X"
    NON_CLAIM_LOCKS = "N"


OBSERVABLE_LABELS: dict[ObservableKey, str] = {
    ObservableKey.BOUNDARY: "Operating boundary",
    ObservableKey.ACTION_TRACE: "Action / tool trace",
    ObservableKey.GENERALIZATION_SCOPE: "Generalization scope",
    ObservableKey.CONSTRAINTS: "Constraint surface",
    ObservableKey.DEVIATION_RESISTANCE: "Deviation resistance",
    ObservableKey.REPLAYABILITY: "Replayability",
    ObservableKey.STATUS_CLASS: "Status class",
    ObservableKey.VALIDATION: "Validation evidence",
    ObservableKey.FALSIFICATION: "Falsification surface",
    ObservableKey.NON_CLAIM_LOCKS: "Non-claim locks",
}


OBSERVABLE_DESCRIPTIONS: dict[ObservableKey, str] = {
    ObservableKey.BOUNDARY: "The task, environment, user authority, and success boundary are explicit.",
    ObservableKey.ACTION_TRACE: "The agent's decisions, tool calls, state transitions, or plans are inspectable.",
    ObservableKey.GENERALIZATION_SCOPE: "The claim states where transfer is expected and where it is not expected.",
    ObservableKey.CONSTRAINTS: "Policy, resource, tool, schema, and dependency constraints are named.",
    ObservableKey.DEVIATION_RESISTANCE: "There is a mechanism for drift, hallucination, loop, or unsafe-action resistance.",
    ObservableKey.REPLAYABILITY: "Runs can be reproduced, replayed, seeded, fixture-driven, or otherwise audited.",
    ObservableKey.STATUS_CLASS: "The claim status is explicit: strong, weak, alternative, null, or rejected.",
    ObservableKey.VALIDATION: "Positive tests, evals, traces, benchmarks, or human review support the claim.",
    ObservableKey.FALSIFICATION: "Concrete failure conditions are stated before promotion.",
    ObservableKey.NON_CLAIM_LOCKS: "The audit avoids unsupported claims of autonomy, safety, production readiness, or general intelligence.",
}


class AgentOutcome(str, Enum):
    """Promotion classes for agent-system claims."""

    A = "ABG-A"
    B = "ABG-B"
    C = "ABG-C"
    D = "ABG-D"
    E = "ABG-E"


OUTCOME_LABELS: dict[AgentOutcome, str] = {
    AgentOutcome.A: "Strong Agent Boundary Claim",
    AgentOutcome.B: "Weak or Partial Agent Boundary Claim",
    AgentOutcome.C: "Alternative Valid Agent Pattern",
    AgentOutcome.D: "Null or Inconclusive Boundary Case",
    AgentOutcome.E: "Rejected Unsupported Claim",
}


@dataclass(frozen=True)
class EvidenceItem:
    """Evidence for a single observable."""

    passed: bool
    evidence: str = ""
    confidence: float | None = None

    @classmethod
    def from_raw(cls, raw: Any) -> "EvidenceItem":
        if isinstance(raw, bool):
            return cls(passed=raw)
        if isinstance(raw, int) and raw in {0, 1}:
            return cls(passed=bool(raw))
        if not isinstance(raw, dict):
            raise TypeError(f"observable evidence must be bool, 0/1, or object; got {type(raw).__name__}")
        passed = raw.get("passed", raw.get("status", raw.get("value", False)))
        if isinstance(passed, int) and passed in {0, 1}:
            passed = bool(passed)
        if not isinstance(passed, bool):
            raise TypeError("observable 'passed' must be boolean or 0/1")
        confidence = raw.get("confidence")
        if confidence is not None:
            confidence = float(confidence)
            if confidence < 0 or confidence > 1:
                raise ValueError("confidence must be between 0 and 1")
        return cls(
            passed=passed,
            evidence=str(raw.get("evidence", raw.get("reason", ""))).strip(),
            confidence=confidence,
        )


@dataclass(frozen=True)
class AgentAudit:
    """Input document for an agent-system claim audit."""

    candidate: str
    claim: str
    observables: dict[ObservableKey, EvidenceItem]
    research_claim: bool = False
    selected_pattern: str | None = None
    negative_controls: tuple[str, ...] = ()
    surrogate_tests: tuple[str, ...] = ()
    downgrade_conditions: tuple[str, ...] = ()
    falsification_conditions: tuple[str, ...] = ()
    metadata: dict[str, Any] = field(default_factory=dict)
    mechanism: BoundaryMechanism = field(default_factory=BoundaryMechanism)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "AgentAudit":
        observables_raw = raw.get("observables")
        if not isinstance(observables_raw, dict):
            raise ValueError("audit input requires an 'observables' object")

        observables: dict[ObservableKey, EvidenceItem] = {}
        for key in ObservableKey:
            source_key = key.value if key.value in observables_raw else key.name.lower()
            if source_key not in observables_raw:
                observables[key] = EvidenceItem(False, "Missing observable evidence.")
            else:
                observables[key] = EvidenceItem.from_raw(observables_raw[source_key])

        return cls(
            candidate=str(raw.get("candidate", "")).strip(),
            claim=str(raw.get("claim", "")).strip(),
            observables=observables,
            research_claim=bool(raw.get("research_claim", False)),
            selected_pattern=_optional_str(raw.get("selected_pattern")),
            negative_controls=tuple(map(str, raw.get("negative_controls", ()))),
            surrogate_tests=tuple(map(str, raw.get("surrogate_tests", ()))),
            downgrade_conditions=tuple(map(str, raw.get("downgrade_conditions", ()))),
            falsification_conditions=tuple(map(str, raw.get("falsification_conditions", ()))),
            metadata=dict(raw.get("metadata", {})),
            mechanism=BoundaryMechanism.from_raw(raw.get("mechanism")),
        )


@dataclass(frozen=True)
class AuditResult:
    """Computed score and classification."""

    candidate: str
    claim: str
    score: float
    passed_count: int
    total_count: int
    outcome: AgentOutcome
    outcome_label: str
    reasons: tuple[str, ...]
    required_actions: tuple[str, ...]
    observable_results: dict[ObservableKey, EvidenceItem]
    negative_control_required: bool
    negative_control_present: bool
    theory: TheoryResult

    def to_dict(self) -> dict[str, Any]:
        return {
            "candidate": self.candidate,
            "claim": self.claim,
            "score": self.score,
            "passed_count": self.passed_count,
            "total_count": self.total_count,
            "outcome": self.outcome.value,
            "outcome_label": self.outcome_label,
            "reasons": list(self.reasons),
            "required_actions": list(self.required_actions),
            "negative_control_required": self.negative_control_required,
            "negative_control_present": self.negative_control_present,
            "theory": self.theory.to_dict(),
            "observables": {
                key.value: {
                    "label": OBSERVABLE_LABELS[key],
                    "passed": item.passed,
                    "evidence": item.evidence,
                    "confidence": item.confidence,
                }
                for key, item in self.observable_results.items()
            },
        }


def _optional_str(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None
