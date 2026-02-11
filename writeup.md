
# Concentrate API Exercise — Writeup

## What I Built

I built a simple **Prompt Lab** app that uses the **Concentrate API** to run some text-processing experiments across different LLM providers. The app tests out different prompts and parameters, then generates a markdown report that compares the results.

## How I Used the API

### API Integration

The **Concentrate API** isn’t exactly like OpenAI’s chat completions format, so here’s what I did:

1. I used `httpx` to send HTTP requests to the API at `https://api.concentrate.ai/v1/responses`
2. For authentication, I used `Authorization: Bearer <API_KEY>`
3. I sent requests with parameters like `model`, `input`, `temperature`, and `max_output_tokens`
4. Then, I parsed the response to get the text from the `output_text` block

### Two LLM Providers

I picked two different models for this exercise:

- **OpenAI**: `gpt-4o-mini` – This one’s fast and cost-effective.
- **Anthropic**: `claude-haiku-3-5` – A newer model from Anthropic.

These models come from the Concentrate model catalog, and the API routes the request to the correct model based on its ID.

### Experimenting with Prompts and Parameters

I tried out three types of prompts to see how each model handles them:

1. **classify_intent** – This one classifies messages into categories like question, request, feedback, etc.
2. **summarize** – This gives you a 2–3 sentence summary of a given text.
3. **extract_actions_json** – It pulls out action items and returns them as structured JSON.

I also played with:

- **temperature**: 0.0 vs 0.7 (This controls randomness)
- **max_tokens**: 256 vs 512
- **inputs**: I used 3 sample inputs (request, feedback, multi-task)

Altogether, I ran 72 API calls (testing different prompts, inputs, temperature settings, and token limits).

## Project Structure

Here’s the file structure for the app:

```
src/prompt_lab/
  main.py            — The entry point that runs the experiments
  config.py          — Stores API keys, base URL, and model settings
  client/concentrate.py  — The Concentrate API client
  experiments/matrix.py   — Runs all the experiments
  experiments/report.py   — Generates the report
  prompts/            — Contains the different prompt templates
  utils/              — Helper functions for I/O
data/samples/        — Sample input data for testing
outputs/             — Where the experiment report gets saved (experiment_report.md)
```

## Findings

Here’s what I found from testing the different models and settings:

- **Intent Classification**: Both models were pretty close in their results. The only real difference was with a message like “Hey, great meeting today…” – OpenAI labeled it as `feedback`, while Anthropic classified it as `greeting` when the temperature was higher.
- **Action Extraction**: Both models returned valid JSON with action items. Anthropic sometimes included extra fields (like `deadline`), but both models did well, even returning `[]` when there were no action items.
- **Summarization**: OpenAI typically gave concise summaries, while Anthropic would sometimes skip summarizing short texts, saying they were “too brief.” Seems like they handle short inputs differently.
- **Parameters**: Adjusting temperature and max_tokens didn’t make a huge difference. In most cases, 256 tokens were more than enough for these tasks.

## Technical Notes

- The Concentrate API isn’t fully compatible with OpenAI’s format. It uses the `/v1/responses` path instead of `/chat/completions`.
- Model slugs are a bit different from the docs, so I used the catalog at `/v1/models` to confirm the right model IDs.
- I managed configuration using `.env` files to store sensitive details like the API key and base URL.

## How to Run

To get the app up and running, here’s what you need to do:

```bash
pip install -e .
python -m prompt_lab.main
```

Once the experiments are done, the results are saved to `outputs/experiment_report.md`.
