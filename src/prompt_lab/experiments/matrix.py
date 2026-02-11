"""
Experiment matrix: runs prompts across models and parameters.
Demonstrates meaningful, repeated interaction with the Concentrate API.
"""

from dataclasses import dataclass, field
from pathlib import Path

from prompt_lab.client import ConcentrateClient, CompletionResult
from prompt_lab.config import (
    DATA_DIR,
    MODELS,
    OUTPUTS_DIR,
    PROMPTS_DIR,
)
from prompt_lab.utils.io import (
    interpolate_prompt,
    load_prompt,
    load_sample_inputs,
)


@dataclass
class ExperimentRun:
    """Single API call result with metadata."""

    prompt_name: str
    input_text: str
    model: str
    model_key: str
    temperature: float
    max_tokens: int
    result: CompletionResult


@dataclass
class ExperimentMatrix:
    """Runs experiments across models, prompts, and parameters."""

    client: ConcentrateClient
    models: dict = field(default_factory=lambda: MODELS)
    prompts_dir: Path = field(default_factory=lambda: PROMPTS_DIR)
    data_dir: Path = field(default_factory=lambda: DATA_DIR)

    def run(
        self,
        prompt_names: list[str] | None = None,
        temperatures: list[float] | None = None,
        max_tokens_list: list[int] | None = None,
        model_keys: list[str] | None = None,
    ) -> list[ExperimentRun]:
        """
        Run experiments: each prompt x each input x each model x each temperature.
        Uses at least OpenAI and Anthropic models.
        """
        prompt_names = prompt_names or ["classify_intent", "summarize"]
        temperatures = temperatures or [0.0, 0.7]
        max_tokens_list = max_tokens_list or [256, 512]
        model_keys = model_keys or ["openai", "anthropic"]

        inputs = load_sample_inputs(self.data_dir)
        runs: list[ExperimentRun] = []

        for pn in prompt_names:
            template = load_prompt(pn, self.prompts_dir)
            for inp in inputs:
                user_content = interpolate_prompt(template, input=inp)
                messages = [{"role": "user", "content": user_content}]

                for mk in model_keys:
                    if mk not in self.models:
                        continue
                    model = self.models[mk]
                    for temp in temperatures:
                        for mt in max_tokens_list:
                            print(
                                f"  [{pn}] {mk} temp={temp} max_tokens={mt}..."
                            )
                            result = self.client.complete(
                                model=model,
                                messages=messages,
                                temperature=temp,
                                max_tokens=mt,
                            )
                            runs.append(
                                ExperimentRun(
                                    prompt_name=pn,
                                    input_text=inp,
                                    model=model,
                                    model_key=mk,
                                    temperature=temp,
                                    max_tokens=mt,
                                    result=result,
                                )
                            )
        return runs
