"""I/O utilities for reading prompts and writing outputs."""

from pathlib import Path


def load_prompt(name: str, prompts_dir: Path) -> str:
    """Load a prompt template by name (e.g. classify_intent, summarize)."""
    path = prompts_dir / f"{name}.txt"
    return path.read_text(encoding="utf-8")


def load_sample_inputs(data_dir: Path) -> list[str]:
    """Load sample inputs from data/samples/sample_inputs.txt, one per non-empty line."""
    path = data_dir / "sample_inputs.txt"
    if not path.exists():
        return ["Hello, please classify this message."]
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    return [ln.strip() for ln in lines if ln.strip()]


def interpolate_prompt(template: str, **kwargs) -> str:
    """Replace {{key}} placeholders in template with kwargs."""
    result = template
    for key, value in kwargs.items():
        result = result.replace("{{" + key + "}}", str(value))
    return result


def ensure_dir(path: Path) -> Path:
    """Ensure directory exists; return path."""
    path.mkdir(parents=True, exist_ok=True)
    return path
