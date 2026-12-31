import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_EMBED_MODEL = os.environ.get("OLLAMA_EMBED_MODEL", "qwen3-embedding:4b")
OLLAMA_EMBED_TIMEOUT_SECONDS = float(os.environ.get("OLLAMA_EMBED_TIMEOUT_SECONDS", "180"))


def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    endpoint = f"{OLLAMA_BASE_URL}/api/embed"
    request = Request(
        endpoint,
        data=json.dumps({"model": OLLAMA_EMBED_MODEL, "input": texts}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=OLLAMA_EMBED_TIMEOUT_SECONDS) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Ollama embed request failed with HTTP {e.code} at {endpoint}: {body}"
        ) from e
    except URLError as e:
        raise RuntimeError(
            f"Could not connect to Ollama at {endpoint}: {e.reason}. "
            "Is `ollama serve` running?"
        ) from e
    except json.JSONDecodeError as e:
        raise RuntimeError(
            f"Ollama embed response at {endpoint} was not valid JSON: {e}"
        ) from e

    if not isinstance(payload, dict):
        raise RuntimeError(
            f"Ollama embed response at {endpoint} is malformed: expected a JSON "
            f"object, got {payload!r}"
        )

    embeddings = payload.get("embeddings")
    if not isinstance(embeddings, list) or len(embeddings) != len(texts) or any(
        not isinstance(vector, list) or not vector for vector in embeddings
    ):
        raise RuntimeError(
            f"Ollama embed response at {endpoint} is malformed: expected "
            f"{len(texts)} non-empty vectors, got {embeddings!r}"
        )
    return embeddings
