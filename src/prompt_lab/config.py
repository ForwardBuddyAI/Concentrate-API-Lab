"""Configuration for Prompt Lab - loads from environment."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root
_root = Path(__file__).resolve().parents[2]
load_dotenv(_root / ".env")
load_dotenv(_root / ".ENV")  # fallback for alternate env file name

CONCENTRATE_API_KEY = os.getenv("CONCENTRATE_API_KEY")
# Base URL: use as-is. Concentrate may expect e.g. https://api.concentrate.ai
# or https://api.concentrate.ai/v1 - set explicitly in .env if default fails
_base = os.getenv("CONCENTRATE_BASE_URL", "https://api.concentrate.ai").rstrip("/")
CONCENTRATE_BASE_URL = _base

# Models from at least two providers (OpenAI and Anthropic)
# Use Concentrate's model slugs from https://api.concentrate.ai/v1/models
MODELS = {
    "openai": "gpt-4o-mini",  # OpenAI
    "anthropic": "claude-haiku-3-5",  # Anthropic (Claude 3.5 Haiku)
    "openai_alt": "gpt-4o",
    "anthropic_alt": "claude-sonnet-4-5",  # Anthropic (Claude Sonnet 4.5)
}

# Project paths
PROJECT_ROOT = _root
DATA_DIR = PROJECT_ROOT / "data" / "samples"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"
