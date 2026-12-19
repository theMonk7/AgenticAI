"""00.08 · First calls: send one prompt to OpenAI (Responses API) and Gemini (Interactions API).

Run from anywhere inside the course repo:
    uv run python 03-MODULES/00-setup-and-orientation/code/00.08-first-calls/hello_llm.py
    uv run python .../hello_llm.py --prompt "Explain MDM in one sentence" --tier smart --only gemini

Keys come from .env (OPENAI_API_KEY, GEMINI_API_KEY). Model IDs come from config/models.toml.
"""

from __future__ import annotations

import argparse
import os
import sys
import time
import tomllib
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

SYSTEM = "You are a concise assistant. Answer in at most two sentences."
DEFAULT_PROMPT = (
    "What is mobile device management, and why would an AI agent help with it?"
)


@dataclass
class Result:
    provider: str
    model: str
    ok: bool
    text: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    seconds: float = 0.0


def find_repo_root(start: Path) -> Path:
    """Walk up from this file until we find pyproject.toml (the course workspace root)."""
    for folder in [start, *start.parents]:
        if (folder / "pyproject.toml").exists():
            return folder
    raise SystemExit(
        "pyproject.toml not found. Run lesson 00.03 first (uv init in the repo root)."
    )


def load_models(root: Path) -> dict[str, dict[str, str]]:
    with open(root / "config" / "models.toml", "rb") as f:  # tomllib needs binary mode
        return tomllib.load(f)


def call_openai(model: str, prompt: str) -> Result:
    import openai  # imported here so a missing Gemini setup doesn't break OpenAI, and vice versa

    client = openai.OpenAI()  # reads OPENAI_API_KEY from the environment
    start = time.perf_counter()
    try:
        response = client.responses.create(
            model=model,
            instructions=SYSTEM,  # the system-level instruction
            input=prompt,  # the user message (a plain string is fine for one turn)
            store=False,  # don't keep this response server-side; we don't need it later
        )
    except openai.AuthenticationError:
        return Result(
            "openai",
            model,
            False,
            "Authentication failed: check OPENAI_API_KEY in .env",
        )
    except openai.RateLimitError as e:
        return Result(
            "openai", model, False, f"Rate limited or out of credit: {e.message}"
        )
    except openai.NotFoundError:
        return Result(
            "openai",
            model,
            False,
            f"Model '{model}' not found: update config/models.toml",
        )
    except openai.APIConnectionError:
        return Result(
            "openai", model, False, "Network error: could not reach the OpenAI API"
        )
    except openai.APIStatusError as e:
        return Result("openai", model, False, f"API error {e.status_code}: {e.message}")
    elapsed = time.perf_counter() - start

    usage = response.usage  # input_tokens, output_tokens, total_tokens (plus details)
    return Result(
        "openai",
        model,
        True,
        response.output_text,  # convenience property: all text output joined
        usage.input_tokens if usage else None,
        usage.output_tokens if usage else None,
        elapsed,
    )


GEMINI_HINTS = {
    400: "bad request (check the model supports this call)",
    401: "authentication failed: check GEMINI_API_KEY",
    403: "permission denied: check the key's project",
    404: "model not found: update config/models.toml",
    429: "rate limited or quota exhausted",
}


def call_gemini(model: str, prompt: str) -> Result:
    from google import genai

    client = genai.Client()  # reads GEMINI_API_KEY from the environment
    start = time.perf_counter()
    try:
        interaction = client.interactions.create(
            model=model,
            system_instruction=SYSTEM,
            input=prompt,
            store=False,  # opt out of server-side storage (default is to store)
        )
    except Exception as e:
        # The SDK raises an API error carrying an HTTP status. Its class name has changed between SDK
        # releases, so read the status defensively instead of depending on one exception type.
        code = getattr(e, "code", None) or getattr(e, "status_code", None)
        if code is None:
            raise  # not an API error (e.g. a bug in our code): let it surface with a full traceback
        hint = GEMINI_HINTS.get(code, "API error")
        return Result(
            "gemini", model, False, f"{code} {hint}: {getattr(e, 'message', e)}"
        )
    elapsed = time.perf_counter() - start

    usage = getattr(
        interaction, "usage", None
    )  # total_input_tokens, total_output_tokens, total_tokens
    return Result(
        "gemini",
        model,
        True,
        interaction.output_text,
        getattr(usage, "total_input_tokens", None),
        getattr(usage, "total_output_tokens", None),
        elapsed,
    )


def print_report(results: list[Result]) -> None:
    print(f"\n{'provider':<8} {'model':<24} {'in':>6} {'out':>6} {'secs':>6}")
    print("-" * 54)
    for r in results:
        if r.ok:
            print(
                f"{r.provider:<8} {r.model:<24} {r.input_tokens or '-':>6} {r.output_tokens or '-':>6} {r.seconds:>6.2f}"
            )
        else:
            print(f"{r.provider:<8} {r.model:<24} {'FAILED':>20}")
    for r in results:
        print(f"\n[{r.provider}] {r.text.strip()}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Send the same prompt to OpenAI and Gemini."
    )
    parser.add_argument("--prompt", default=DEFAULT_PROMPT)
    parser.add_argument(
        "--tier", default="cheap", help="logical model name in config/models.toml"
    )
    parser.add_argument(
        "--only", choices=["openai", "gemini"], help="call just one provider"
    )
    args = parser.parse_args()

    root = find_repo_root(Path(__file__).resolve())
    load_dotenv(root / ".env")
    models = load_models(root)

    calls = {
        # "openai": (call_openai, "OPENAI_API_KEY"),
        "gemini": (call_gemini, "GEMINI_API_KEY"),
    }
    results: list[Result] = []
    for provider, (fn, key_name) in calls.items():
        if args.only and provider != args.only:
            continue
        print(models)
        print(provider)
        print(args)
        model = models[provider][args.tier]
        print(f"The model used is {model} and tier is {args.tier}")
        if not os.getenv(key_name):
            results.append(
                Result(provider, model, False, f"{key_name} is not set: add it to .env")
            )
            continue
        # results.append(fn(model, args.prompt))

    print_report(results)
    return (
        0 if all(r.ok for r in results) else 1
    )  # non-zero exit lets scripts and CI detect failure


if __name__ == "__main__":
    sys.exit(main())
