"""Command-line interface for agent-boundary-gate."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from agent_boundary_gate.scoring import dump_json, evaluate_audit, load_audit, result_to_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="abg",
        description="Evaluate an agent-system claim against a ten-observable evidence gate.",
    )
    parser.add_argument("audit_file", help="Path to a JSON audit document.")
    parser.add_argument(
        "--format",
        choices=("json", "markdown"),
        default="markdown",
        help="Output format.",
    )
    parser.add_argument(
        "--fail-under",
        type=float,
        default=None,
        help="Exit with status 2 if the computed score is below this threshold.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional output file path.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        result = evaluate_audit(load_audit(args.audit_file))
    except Exception as exc:  # noqa: BLE001 - CLI should return clean operator errors.
        print(f"abg: {exc}", file=sys.stderr)
        return 1

    rendered = dump_json(result.to_dict()) if args.format == "json" else result_to_markdown(result)
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")

    if args.fail_under is not None and result.score < args.fail_under:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

