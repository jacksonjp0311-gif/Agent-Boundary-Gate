# Agent Boundary Gate Operating Notes

This repository implements a conservative claim-classification gate for agent-system evidence.

Before promoting a feature or claim:

```powershell
python -m pytest
python -m agent_boundary_gate.cli examples/strong_claim.json --fail-under 1.0
```

Do not weaken the non-claim locks. The project must not imply proof of autonomy, consciousness, AGI, safety, production readiness, or universal correctness.

Changes should preserve:

- ten-observable scoring,
- explicit outcome classes,
- downgrade behavior,
- negative-control and surrogate-test support,
- falsification surfaces,
- framework neutrality.

