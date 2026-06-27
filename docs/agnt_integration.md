# AGNT Integration

Agent Boundary Gate is useful in AGNT as a promotion and registry gate. It should sit between raw agent execution and any claim that a skill, plugin, workflow, or agent behavior is stable enough to reuse.

## Integration Shape

```text
AGNT run trace
  -> extract boundary, tools, constraints, retries, outcomes, failures
  -> write ABG audit JSON
  -> run abg
  -> store outcome in AGNT registry or ledger
```

## What AGNT Can Gate

AGNT can use `ABG-A` through `ABG-E` for:

- skill promotion,
- plugin registration,
- tool-use reliability,
- agent memory behavior,
- workflow reuse,
- multi-agent coordination claims,
- release-readiness language,
- non-claim lock enforcement.

## Suggested Registry Fields

```json
{
  "capability": "source-grounded research summary",
  "abg_outcome": "ABG-A",
  "mechanism_class": "mechanism-strong",
  "boundary": "retrieval-backed summary tasks",
  "selected_invariant": "source-grounded bounded completion",
  "downgrade_conditions": [
    "missing traces",
    "failed citation validation",
    "unsupported transfer scope"
  ],
  "last_audit_file": "audits/research_summary.json"
}
```

## Promotion Policy

A practical AGNT policy:

| Outcome | AGNT action |
| --- | --- |
| `ABG-A` | Promote into trusted registry for the stated boundary. |
| `ABG-B` | Allow guarded reuse; keep warnings and required actions visible. |
| `ABG-C` | Register as a different pattern, not the original claim. |
| `ABG-D` | Keep experimental; do not promote. |
| `ABG-E` | Reject the claim and block promotional language. |

## Non-Claim Lock

AGNT should not let an ABG result imply proof of autonomy, safety, consciousness, AGI, production readiness, or universal correctness. The gate only says whether submitted evidence supports the submitted bounded claim.

