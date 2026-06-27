"""Scoring and classification logic."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from agent_boundary_gate.models import (
    AgentAudit,
    AgentOutcome,
    AuditResult,
    OUTCOME_LABELS,
    ObservableKey,
)
from agent_boundary_gate.theory import BoundaryMechanismClass, evaluate_mechanism


CORE_KEYS = (
    ObservableKey.BOUNDARY,
    ObservableKey.ACTION_TRACE,
    ObservableKey.GENERALIZATION_SCOPE,
    ObservableKey.CONSTRAINTS,
    ObservableKey.STATUS_CLASS,
    ObservableKey.NON_CLAIM_LOCKS,
)


def load_audit(path: str | Path) -> AgentAudit:
    """Load an audit document from JSON."""

    path = Path(path)
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("audit file must contain a JSON object")
    audit = AgentAudit.from_dict(raw)
    if not audit.candidate:
        raise ValueError("audit input requires a non-empty 'candidate'")
    if not audit.claim:
        raise ValueError("audit input requires a non-empty 'claim'")
    return audit


def evaluate_audit(audit: AgentAudit) -> AuditResult:
    """Evaluate an agent-system claim using the ten-observable gate."""

    passed_count = sum(1 for item in audit.observables.values() if item.passed)
    total_count = len(ObservableKey)
    score = passed_count / total_count
    missing = [key for key, item in audit.observables.items() if not item.passed]
    negative_control_present = bool(audit.negative_controls or audit.surrogate_tests)
    negative_control_required = audit.research_claim
    theory = evaluate_mechanism(audit.mechanism)

    reasons: list[str] = []
    required_actions: list[str] = []

    if negative_control_required and not negative_control_present:
        reasons.append("Research-style claim lacks a negative control or surrogate test.")
        required_actions.append(
            "Add at least one negative control, comparison case, null case, rejected case, or surrogate perturbation."
        )

    if not audit.observables[ObservableKey.NON_CLAIM_LOCKS].passed:
        required_actions.append("Restore non-claim locks before promotion.")

    if theory.mechanism_class is BoundaryMechanismClass.REJECTED:
        required_actions.append("Identify the agent boundary-selection surface before promotion.")
    elif theory.mechanism_class is BoundaryMechanismClass.NULL:
        required_actions.append("Add the reduction, selected invariant, or transition mechanism that explains the agent behavior.")
    elif theory.mechanism_class is BoundaryMechanismClass.WEAK:
        required_actions.append("Complete the lock-resistance and surrogate-prediction mechanism before strong promotion.")

    for field_name in theory.missing_fields:
        required_actions.append(f"Provide mechanism field: {field_name}.")

    if missing:
        for key in missing:
            required_actions.append(f"Provide evidence for {key.value}: {key.name.lower().replace('_', ' ')}.")

    outcome = _classify(audit, score, negative_control_required, negative_control_present, theory.mechanism_class)

    if outcome is AgentOutcome.A:
        reasons.append("All ten observables pass and the boundary-selection mechanism is strong.")
    elif outcome is AgentOutcome.B:
        reasons.append("The claim has substantial support but fails at least one strong-promotion observable.")
    elif outcome is AgentOutcome.C:
        reasons.append("The evidence supports an alternative valid pattern rather than the asserted strong claim.")
    elif outcome is AgentOutcome.D:
        reasons.append("A boundary or trace exists, but the evidence does not force a promoted claim.")
    else:
        reasons.append("The claim is unsupported, post-hoc, or missing core boundary evidence.")
    reasons.extend(theory.reasons)

    return AuditResult(
        candidate=audit.candidate,
        claim=audit.claim,
        score=round(score, 3),
        passed_count=passed_count,
        total_count=total_count,
        outcome=outcome,
        outcome_label=OUTCOME_LABELS[outcome],
        reasons=tuple(dict.fromkeys(reasons)),
        required_actions=tuple(dict.fromkeys(required_actions)),
        observable_results=audit.observables,
        negative_control_required=negative_control_required,
        negative_control_present=negative_control_present,
        theory=theory,
    )


def _classify(
    audit: AgentAudit,
    score: float,
    negative_control_required: bool,
    negative_control_present: bool,
    mechanism_class: BoundaryMechanismClass,
) -> AgentOutcome:
    passed = audit.observables
    all_passed = all(item.passed for item in passed.values())
    core_passed = all(passed[key].passed for key in CORE_KEYS)
    selected_pattern = (audit.selected_pattern or "").lower()
    claim_text = audit.claim.lower()

    if (
        all_passed
        and mechanism_class is BoundaryMechanismClass.STRONG
        and (not negative_control_required or negative_control_present)
    ):
        return AgentOutcome.A

    if mechanism_class is BoundaryMechanismClass.ALTERNATIVE:
        if score >= 0.6 and passed[ObservableKey.STATUS_CLASS].passed:
            return AgentOutcome.C

    if mechanism_class is BoundaryMechanismClass.REJECTED:
        return AgentOutcome.E

    if "alternative" in selected_pattern or "alternative" in claim_text:
        if score >= 0.6 and passed[ObservableKey.STATUS_CLASS].passed:
            return AgentOutcome.C

    if not passed[ObservableKey.BOUNDARY].passed or not passed[ObservableKey.ACTION_TRACE].passed:
        return AgentOutcome.E

    if score < 0.4:
        return AgentOutcome.E

    if passed[ObservableKey.BOUNDARY].passed and score < 0.7:
        return AgentOutcome.D

    if core_passed and score >= 0.7:
        return AgentOutcome.B

    return AgentOutcome.D


def result_to_markdown(result: AuditResult) -> str:
    """Render a compact Markdown report."""

    lines = [
        f"# Agent Boundary Gate Report: {result.candidate}",
        "",
        f"**Claim:** {result.claim}",
        f"**Outcome:** {result.outcome.value} - {result.outcome_label}",
        f"**Score:** {result.passed_count}/{result.total_count} ({result.score:.3f})",
        f"**Mechanism:** {result.theory.mechanism_class.value} ({result.theory.mechanism_score:.3f})",
        f"**Negative control required:** {str(result.negative_control_required).lower()}",
        f"**Negative control present:** {str(result.negative_control_present).lower()}",
        "",
        "## Reasons",
    ]
    lines.extend(f"- {reason}" for reason in result.reasons)
    lines.extend(["", "## Observable Results", "", "| Key | Passed | Evidence |", "| --- | --- | --- |"])
    for key, item in result.observable_results.items():
        evidence = item.evidence.replace("|", "\\|") if item.evidence else ""
        lines.append(f"| {key.value} | {str(item.passed).lower()} | {evidence} |")
    if result.required_actions:
        lines.extend(["", "## Required Actions"])
        lines.extend(f"- {action}" for action in result.required_actions)
    return "\n".join(lines) + "\n"


def dump_json(data: dict[str, Any]) -> str:
    return json.dumps(data, indent=2, sort_keys=True) + "\n"
