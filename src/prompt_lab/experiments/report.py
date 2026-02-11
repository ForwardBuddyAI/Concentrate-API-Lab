"""Generate experiment reports from runs."""

from pathlib import Path

from prompt_lab.experiments.matrix import ExperimentRun


def format_report(runs: list[ExperimentRun], output_dir: Path) -> str:
    """Write a markdown report and return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "experiment_report.md"

    lines = [
        "# Concentrate API Experiment Report",
        "",
        f"Total API calls: {len(runs)}",
        "",
        "## By prompt",
        "",
    ]

    by_prompt: dict[str, list[ExperimentRun]] = {}
    for r in runs:
        by_prompt.setdefault(r.prompt_name, []).append(r)

    for pn, pruns in sorted(by_prompt.items()):
        lines.append(f"### {pn}")
        lines.append("")
        for r in pruns:
            rr = r.result
            usage = rr.usage or {}
            tok = usage.get("total_tokens", "?")
            lat = f"{rr.latency_ms:.0f}ms" if rr.latency_ms else "?"
            lines.append(f"- **Model**: {rr.model} ({rr.provider})")
            lines.append(f"  - temp={r.temperature}, max_tokens={r.max_tokens}")
            lines.append(f"  - tokens={tok}, latency={lat}")
            lines.append(f"  - input: _{r.input_text[:60]}..._" if len(r.input_text) > 60 else f"  - input: _{r.input_text}_")
            content = (rr.content or "").strip()
            if len(content) > 200:
                content = content[:200] + "..."
            lines.append(f"  - output: `{content}`")
            lines.append("")
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    return str(report_path)
