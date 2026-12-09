import os

from dotenv import load_dotenv

load_dotenv()  # reads .env from the current directory or the nearest parent

REQUIRED = ["OPENAI_API_KEY", "GEMINI_API_KEY"]
missing = [k for k in REQUIRED if not os.getenv(k)]
if missing:
    raise SystemExit(
        f"Missing environment variables: {', '.join(missing)}. Copy .env.example to .env and fill them in."
    )


def mask(value: str) -> str:
    """Show only enough to recognise which key is loaded."""
    return value[:4] + "…" + value[-4:] if len(value) > 12 else "****"


print("OpenAI key loaded:", mask(os.environ["OPENAI_API_KEY"]))
