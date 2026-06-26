from __future__ import annotations

import argparse
import json
from typing import Optional, Sequence

from .generator import generate_interview_prep


def build_report(job_description: str) -> dict:
    return generate_interview_prep(job_description)


def format_report(report: dict) -> str:
    lines = ["Interview Prep Assistant", "========================"]
    lines.append("Likely questions:")
    for index, question in enumerate(report.get("questions", []), start=1):
        lines.append(f"{index}. {question}")

    lines.append("")
    lines.append("Prep tips:")
    for index, tip in enumerate(report.get("tips", []), start=1):
        lines.append(f"{index}. {tip}")

    lines.append("")
    lines.append("Sample answers:")
    for index, answer in enumerate(report.get("sample_answers", []), start=1):
        lines.append(f"{index}. {answer}")

    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Generate interview prep guidance from a job description")
    parser.add_argument("job_description", nargs="*", help="Job description or keywords")
    parser.add_argument("--json", action="store_true", help="Print the report as JSON")
    args = parser.parse_args(argv)

    description = " ".join(args.job_description).strip()
    if not description:
        description = input("Paste the job description: ").strip()

    report = build_report(description)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
