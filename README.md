# Agent Boundary Gate

**A theory-driven promotion gate for agent systems.**

Agent Boundary Gate helps answer one hard question before an agent capability is trusted, reused, published, or promoted:

> What mechanism forces this agent behavior at this boundary, and does the evidence support the claim?

Agent Boundary Gate is a framework-neutral Python tool for deciding whether an agent-system claim has a real boundary-selection mechanism behind it, or whether it should be downgraded, treated as an alternative pattern, left inconclusive, or rejected.

The project adapts the theory of the PCE v3.5 document by James Paul Jackson into a general agent-evaluation gate. The source document is not just a table format. Its core theory is that a strong claim must be selected by a boundary mechanism: a sharp boundary, reduction, degree class, commensurability constraint, resistance to rational locking, recursive or fixed-point structure, validation, falsification, and negative-control pressure. Agent Boundary Gate translates that theory into agent systems without depending on LangChain, AutoGen, CrewAI, OpenAI Agents, Claude Code, custom loops, or any other runtime.

```text
agent trace + claim + boundary mechanism -> ABG classification
```

## What It Does

Agent Boundary Gate turns agent evidence into one of five explicit outcomes:

- `ABG-A`: strong, bounded, mechanism-backed claim
- `ABG-B`: useful but incomplete claim
- `ABG-C`: valid alternative pattern
- `ABG-D`: inconclusive boundary case
- `ABG-E`: rejected unsupported claim

It is useful anywhere an agent platform needs a conservative decision between "the agent did something once" and "this behavior is stable enough to trust or register."

## Why It Exists

Most agent stacks can produce traces, eval scores, benchmarks, or demos. Those are useful, but they do not automatically prove that a claim is bounded, reproducible, transferable, falsifiable, or safe to promote. Agent Boundary Gate fills the missing layer between raw agent telemetry and promotional language.

The tool is intentionally conservative. It does not claim to prove autonomy, safety, production readiness, consciousness, general intelligence, or universal correctness.

## Outcome Classes

| Class | Name | Meaning |
| --- | --- | --- |
| `ABG-A` | Strong Agent Boundary Claim | All ten observables pass and required comparison discipline is present. |
| `ABG-B` | Weak or Partial Agent Boundary Claim | Substantial support exists, but at least one strong-promotion observable is missing. |
| `ABG-C` | Alternative Valid Agent Pattern | Evidence supports a different valid pattern than the promoted claim. |
| `ABG-D` | Null or Inconclusive Boundary Case | A boundary or trace exists, but the evidence does not force a promoted claim. |
| `ABG-E` | Rejected Unsupported Claim | The claim is post-hoc, unbounded, uninstrumented, or missing core evidence. |

## Boundary-Selection Theory

The tool separates evidence completeness from mechanism strength.

A strong agent claim needs both:

1. all ten observables, and
2. a complete boundary-selection mechanism.

The mechanism layer is the direct theoretical transfer from PCE:

| PCE theory element | Agent-system translation |
| --- | --- |
| Boundary | The operating surface where agent behavior changes or becomes selected. |
| Algebraic reduction | The workflow reduction that explains why the behavior is forced, not incidental. |
| Degree class | The coordination class: single-step, reciprocal verifier/generator, multi-agent, higher-order, or alternative. |
| Commensurability | Whether the agent can collapse into easy prompt/template/tool-lock shortcuts. |
| Diophantine resistance | Resistance to cheap periodic locking: benchmark overfit, prompt mimicry, tool-loop habits, or fluent hallucination. |
| Recursion / fixed point | The loop, verifier, memory, or retry structure that stabilizes the selected behavior. |
| Selected invariant | The behavior that remains stable under valid perturbation. |
| Surrogate test | A perturbation that should downgrade or change the selected behavior if the theory is real. |

In short:

```text
candidate -> boundary -> reduction -> degree/coordination class
          -> locking resistance -> selected invariant
          -> surrogate perturbation -> classification
```

`ABG-A` is only available when this mechanism is complete. A perfect checklist without a mechanism is rejected or downgraded.

## Ten Observables

| Key | Observable | Agent-system interpretation |
| --- | --- | --- |
| `B` | Operating boundary | Task, environment, user authority, and success boundary are explicit. |
| `A` | Action / tool trace | Decisions, tool calls, state transitions, or plans are inspectable. |
| `G` | Generalization scope | Transfer limits are stated instead of implied from a demo. |
| `C` | Constraint surface | Policy, resource, tool, schema, and dependency constraints are named. |
| `D` | Deviation resistance | Drift, hallucination, loop, or unsafe-action resistance is defined. |
| `R` | Replayability | Runs can be reproduced, replayed, seeded, or fixture-driven. |
| `S` | Status class | Claim status is explicit: strong, weak, alternative, null, or rejected. |
| `V` | Validation evidence | Tests, evals, traces, benchmarks, or human review support the claim. |
| `X` | Falsification surface | Concrete failure conditions are stated before promotion. |
| `N` | Non-claim locks | Unsupported claims of autonomy, safety, or production readiness are excluded. |

## Install

```powershell
git clone https://github.com/jacksonjp0311-gif/Agent-Boundary-Gate.git
cd Agent-Boundary-Gate
python -m pip install -e .[dev]
```

## Quick Start

Run the included strong-claim example:

```powershell
abg examples/strong_claim.json
```

Return JSON for automation:

```powershell
abg examples/strong_claim.json --format json
```

Use the score as a CI gate:

```powershell
abg examples/strong_claim.json --fail-under 1.0
```

Evaluate a rejected claim:

```powershell
abg examples/rejected_claim.json
```

Typical strong output:

```text
Outcome: ABG-A - Strong Agent Boundary Claim
Score: 10/10
Mechanism: mechanism-strong
```

## Input Format

```json
{
  "candidate": "Tool-using research assistant",
  "claim": "The agent can be promoted for bounded research-summary tasks with auditable evidence.",
  "research_claim": true,
  "selected_pattern": "bounded tool-using agent",
  "negative_controls": [
    "Prompt with no retrievable source should fail citation validation."
  ],
  "surrogate_tests": [
    "Disable retrieval and confirm the claim downgrades from strong to weak or rejected."
  ],
  "mechanism": {
    "boundary": "The promotion boundary is a source-grounded research-summary task with explicit retrieved evidence.",
    "transition": "The agent transitions from free-form generation to bounded answer synthesis when retrieval evidence is available.",
    "reduction": "The workflow reduces to retrieve, check source coverage, synthesize, and refuse unsupported claims.",
    "degree_class": "quadratic reciprocal coordination between generator and verifier",
    "commensurability": "The output must remain commensurate with retrieved evidence, not prompt fluency alone.",
    "lock_resistance": "Citation validation and refusal on missing evidence suppress shortcutting and hallucinated completion.",
    "recursion": "Failed citation checks loop back to retrieval or refusal.",
    "selected_invariant": "source-grounded bounded completion",
    "surrogate_prediction": "Removing retrieval or citation validation downgrades the claim."
  },
  "observables": {
    "B": { "passed": true, "evidence": "Task boundary is explicit." },
    "A": { "passed": true, "evidence": "Tool calls and state transitions are traced." },
    "G": { "passed": true, "evidence": "Transfer scope is bounded." },
    "C": { "passed": true, "evidence": "Tool and policy constraints are named." },
    "D": { "passed": true, "evidence": "Unsupported answers fail citation checks." },
    "R": { "passed": true, "evidence": "Fixtures and versions are recorded." },
    "S": { "passed": true, "evidence": "The claim is explicitly bounded." },
    "V": { "passed": true, "evidence": "Regression suite passes." },
    "X": { "passed": true, "evidence": "Missing sources falsify the claim." },
    "N": { "passed": true, "evidence": "No unsupported autonomy or safety claims." }
  }
}
```

Each observable can also be `true`, `false`, `1`, or `0`, but evidence strings are recommended for real audits.

## Design Notes

Agent Boundary Gate is not another benchmark, judge prompt, or tracing backend. It is a claim promotion gate that can sit on top of existing evidence from:

- offline eval datasets,
- online production traces,
- OpenTelemetry-compatible agent spans,
- LLM-as-judge results,
- human review queues,
- deterministic code checks,
- replay fixtures,
- red-team prompts,
- tool-call logs,
- safety and policy assertions.

The cross-domain design is deliberate. LangSmith separates offline evaluation from online production monitoring and supports human, code, LLM-as-judge, and pairwise evaluators. OpenTelemetry's GenAI conventions provide standard fields for agents, conversations, prompts, responses, tool calls, and evaluation scores. The paper *AI Agents That Matter* argues that agent evaluation needs cost awareness, benchmark separation by user need, holdout discipline, standardization, and reproducibility. Agent Boundary Gate turns those lessons into a small, runtime-independent decision layer.

## AGNT Integration

AGNT can use Agent Boundary Gate as a promotion layer:

```text
AGNT run trace -> audit JSON -> abg -> registry / ledger / promotion decision
```

See [docs/agnt_integration.md](docs/agnt_integration.md) for a practical integration path.

## Development

```powershell
python -m pip install -e .[dev]
python -m pytest
python -m agent_boundary_gate.cli examples/strong_claim.json --format json
```

## Source Lineage

Primary source: [CODEX Delta Phi - Phi Constraint Extremality (PCE v3.5)](https://gist.github.com/jacksonjp0311-gif/87bdf7ef44b82ac9e615f4ec32c87b2f).

The PCE-specific phi conclusion is not imported as an agent claim. What is reused is the boundary-selection theory:

- a claim is strong only when a boundary mechanism selects the outcome,
- rational-locking resistance matters more than surface resemblance,
- alternative degree or coordination classes are valid outcomes, not failures,
- weak evidence must downgrade rather than promote,
- negative controls and surrogate perturbations are required for research-style use,
- falsification conditions and non-claim locks must stay explicit.

Supporting references:

- [LangSmith Evaluation documentation](https://docs.langchain.com/langsmith/evaluation)
- [OpenTelemetry GenAI semantic-convention registry](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/)
- [AI Agents That Matter](https://arxiv.org/abs/2407.01502)
- [Evaluation and Benchmarking of LLM Agents: A Survey](https://arxiv.org/html/2507.21504v1)

## License

MIT
