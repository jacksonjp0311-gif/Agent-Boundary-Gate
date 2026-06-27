# Agent Boundary Gate

Agent Boundary Gate is a framework-neutral Python tool for deciding whether an agent-system claim is ready to be promoted, should be downgraded, should be treated as an alternative valid pattern, is inconclusive, or should be rejected.

The project adapts the discipline of the PCE v3.5 document by James Paul Jackson into a general agent-evaluation gate. The source document requires candidate scoring, classification, downgrade rules, negative controls, surrogate tests, falsification surfaces, and non-claim locks. Agent Boundary Gate applies that same operating logic to agent-based systems without depending on LangChain, AutoGen, CrewAI, OpenAI Agents, Claude Code, custom loops, or any other specific runtime.

## Why It Exists

Most agent stacks can produce traces, eval scores, benchmarks, or demos. Those are useful, but they do not automatically prove that a claim is bounded, reproducible, transferable, falsifiable, or safe to promote. Agent Boundary Gate fills the missing layer between raw agent telemetry and promotional language.

It asks a narrower question:

> Does the evidence support the claim being made about this agent system?

The tool is intentionally conservative. It does not claim to prove autonomy, safety, production readiness, consciousness, general intelligence, or universal correctness.

## Outcome Classes

| Class | Name | Meaning |
| --- | --- | --- |
| `ABG-A` | Strong Agent Boundary Claim | All ten observables pass and required comparison discipline is present. |
| `ABG-B` | Weak or Partial Agent Boundary Claim | Substantial support exists, but at least one strong-promotion observable is missing. |
| `ABG-C` | Alternative Valid Agent Pattern | Evidence supports a different valid pattern than the promoted claim. |
| `ABG-D` | Null or Inconclusive Boundary Case | A boundary or trace exists, but the evidence does not force a promoted claim. |
| `ABG-E` | Rejected Unsupported Claim | The claim is post-hoc, unbounded, uninstrumented, or missing core evidence. |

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
cd "$env:USERPROFILE\OneDrive\Desktop\agent-boundary-gate"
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

## Development

```powershell
python -m pip install -e .[dev]
python -m pytest
python -m agent_boundary_gate.cli examples/strong_claim.json --format json
```

## Source Lineage

Primary source: [CODEX Delta Phi - Phi Constraint Extremality (PCE v3.5)](https://gist.github.com/jacksonjp0311-gif/87bdf7ef44b82ac9e615f4ec32c87b2f).

The PCE-specific math is not imported as an agent claim. What is reused is the operational structure:

- score every candidate against a complete observable surface,
- assign one explicit outcome class,
- require negative controls for research-style claims,
- downgrade weak evidence instead of promoting it,
- preserve alternative/null/rejected cases,
- state falsification conditions,
- preserve non-claim locks.

Supporting references:

- [LangSmith Evaluation documentation](https://docs.langchain.com/langsmith/evaluation)
- [OpenTelemetry GenAI semantic-convention registry](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/)
- [AI Agents That Matter](https://arxiv.org/abs/2407.01502)
- [Evaluation and Benchmarking of LLM Agents: A Survey](https://arxiv.org/html/2507.21504v1)

## License

MIT

