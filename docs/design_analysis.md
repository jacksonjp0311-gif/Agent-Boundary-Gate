# Design Analysis

## Deep Extraction From The Source Document

The source gist is a PCE v3.5 LaTeX artifact. Its direct subject is phi constraint extremality, but the reusable engineering contribution is broader: it defines a disciplined promotion protocol for candidate claims.

The important structure is:

1. A candidate must be evaluated against a complete observable vector.
2. The result must be assigned to one explicit outcome class.
3. Strong claims require all required observables.
4. Weak claims must be downgraded, not forced upward.
5. Alternative, null, and rejected cases are preserved instead of hidden.
6. Research-style use requires negative controls or surrogate tests.
7. Falsification and rejection conditions must be written down.
8. Non-claim locks prevent the tool from becoming a universalizing claim engine.

For agent systems, this maps cleanly to a recurring failure mode: teams often promote a system because it worked on one benchmark, one impressive trace, one hand-picked workflow, or one production anecdote. Agent Boundary Gate makes the promotion decision depend on complete evidence instead of resemblance to success.

## Generalization From PCE To Agents

The original PCE observables are:

`B, A, G, C, D, R, S, V, X, N`

Agent Boundary Gate keeps the ten-slot structure but changes the interpretation:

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

This preserves the source document's method while removing phi-specific mathematics.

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

