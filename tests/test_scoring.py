from agent_boundary_gate import AgentOutcome, evaluate_audit, load_audit


def test_strong_claim_scores_abg_a():
    result = evaluate_audit(load_audit("examples/strong_claim.json"))

    assert result.score == 1.0
    assert result.outcome is AgentOutcome.A
    assert result.negative_control_present is True


def test_rejected_claim_scores_abg_e():
    result = evaluate_audit(load_audit("examples/rejected_claim.json"))

    assert result.outcome is AgentOutcome.E
    assert result.score < 0.4
    assert result.negative_control_present is False


def test_research_claim_without_negative_control_is_not_abg_a():
    audit = load_audit("examples/strong_claim.json")
    audit = audit.__class__(
        candidate=audit.candidate,
        claim=audit.claim,
        observables=audit.observables,
        research_claim=True,
        selected_pattern=audit.selected_pattern,
        negative_controls=(),
        surrogate_tests=(),
        downgrade_conditions=audit.downgrade_conditions,
        falsification_conditions=audit.falsification_conditions,
        metadata=audit.metadata,
        mechanism=audit.mechanism,
    )

    result = evaluate_audit(audit)

    assert result.score == 1.0
    assert result.outcome is AgentOutcome.B
    assert "negative control" in " ".join(result.required_actions).lower()


def test_complete_observables_without_mechanism_cannot_be_abg_a():
    audit = load_audit("examples/strong_claim.json")
    audit = audit.__class__(
        candidate=audit.candidate,
        claim=audit.claim,
        observables=audit.observables,
        research_claim=audit.research_claim,
        selected_pattern=audit.selected_pattern,
        negative_controls=audit.negative_controls,
        surrogate_tests=audit.surrogate_tests,
        downgrade_conditions=audit.downgrade_conditions,
        falsification_conditions=audit.falsification_conditions,
        metadata=audit.metadata,
    )

    result = evaluate_audit(audit)

    assert result.score == 1.0
    assert result.outcome is AgentOutcome.E
    assert result.theory.mechanism_class.value == "mechanism-rejected"
