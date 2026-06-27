# Design Analysis

## Deep Extraction From The Source Document

The source gist is a PCE v3.5 LaTeX artifact. Its direct subject is phi constraint extremality, but the reusable engineering contribution is not merely the table shape. The deeper theory is boundary-selected extremality: a candidate outcome becomes strong only when a boundary, reduction, degree class, commensurability constraint, locking-resistance mechanism, recursive structure, validation, negative control, and falsification surface all point to the same selected invariant.

The important theoretical structure is:

1. A candidate must identify the boundary where selection occurs.
2. A reduction must explain why the outcome is forced rather than observed post hoc.
3. The degree or coordination class determines what kind of invariant is expected.
4. Strong claims require resistance to cheap rational locking or shortcut capture.
5. Surrogate perturbations should change or downgrade the selected outcome predictably.
6. Weak claims must be downgraded, not forced upward.
7. Alternative, null, and rejected cases are preserved instead of hidden.
8. Falsification and non-claim locks prevent universalizing drift.

For agent systems, this maps cleanly to a recurring failure mode: teams often promote a system because it worked on one benchmark, one impressive trace, one hand-picked workflow, or one production anecdote. Agent Boundary Gate makes the promotion decision depend on complete evidence instead of resemblance to success.

## Generalization From PCE To Agents

The original PCE observables are:

`B, A, G, C, D, R, S, V, X, N`

Agent Boundary Gate keeps the ten-slot observable surface but adds a separate mechanism object. The observables ask whether evidence exists. The mechanism asks whether the evidence explains selection.

- `B`: agent operating boundary
- `A`: action/tool trace
- `G`: generalization scope
- `C`: constraint surface
- `D`: deviation resistance
- `R`: replayability
- `S`: status class
- `V`: validation evidence
- `X`: falsification surface
- `N`: non-claim locks

This preserves the source document's theory while removing the phi-specific conclusion. The agent-system analogue of Diophantine resistance is resistance to shortcut locking: benchmark overfit, prompt mimicry, tool-loop habits, fluent unsupported completion, and brittle scaffold artifacts.

## Mechanism Object

The mechanism object encodes:

- `boundary`: where the agent behavior is selected,
- `transition`: what changes at that boundary,
- `reduction`: what workflow or control law explains the behavior,
- `degree_class`: the coordination class of the agent system,
- `commensurability`: how the system avoids easy template or benchmark locking,
- `lock_resistance`: concrete resistance to shortcut capture,
- `recursion`: verifier, retry, memory, or fixed-point structure,
- `selected_invariant`: the stable behavior being claimed,
- `surrogate_prediction`: what perturbation should downgrade or change the outcome.

This is the theory-bearing layer. An audit can score 10/10 on surface evidence and still fail if the mechanism is absent.

## Cross-Domain Evolution

The implementation was shaped by four external evaluation domains:

- Agent evaluation platforms distinguish offline evals, online monitoring, human review, code checks, and LLM judges.
- Observability standards expose agent, conversation, prompt, response, tool-call, and evaluation fields that can feed this gate.
- Agent-evaluation research warns against accuracy-only claims, missing holdouts, overfitting, and irreproducibility.
- Safety and governance practice requires explicit scope, failure conditions, and claim boundaries.

The result is intentionally not a replacement for LangSmith, OpenTelemetry, benchmark suites, red-team harnesses, or human review. It is a common classification layer that can consume evidence from any of them.

## What The Tool Does Not Claim

Agent Boundary Gate does not prove:

- production readiness,
- safety,
- autonomy,
- general intelligence,
- consciousness,
- universal correctness,
- compliance with a regulated domain.

It only classifies whether the submitted evidence supports the submitted claim.
