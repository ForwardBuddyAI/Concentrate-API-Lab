"""
Prompt Lab - Concentrate API experiment runner.

Uses the Concentrate API to run prompts across multiple LLM providers
(OpenAI and Anthropic) with different parameters.
"""

import sys

from prompt_lab.client import ConcentrateClient
from prompt_lab.config import CONCENTRATE_API_KEY, MODELS, OUTPUTS_DIR
from prompt_lab.experiments import ExperimentMatrix, format_report


def main() -> int:
    if not CONCENTRATE_API_KEY:
        print("Error: CONCENTRATE_API_KEY not set. Copy .env.example to .env and add your key.")
        return 1

    client = ConcentrateClient()
    matrix = ExperimentMatrix(client=client)

    print("Concentrate API Prompt Lab")
    print(f"Models: {list(MODELS.keys())}")
    print("Running experiments (classify_intent, summarize × OpenAI, Anthropic × temp 0.0, 0.7)...")
    print()

    runs = matrix.run(
        prompt_names=["classify_intent", "summarize", "extract_actions_json"],
        temperatures=[0.0, 0.7],
        max_tokens_list=[256, 512],
        model_keys=["openai", "anthropic"],
    )

    print(f"\nCompleted {len(runs)} API calls.")

    report_path = format_report(runs, OUTPUTS_DIR)
    print(f"Report saved to: {report_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
