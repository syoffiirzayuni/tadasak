import json
import logging
import os
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

from app.prompts import EXTRACTION_SYSTEM_INSTRUCTION
from app.schemas import Evidence, ExtractionResponse


SERVICE_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(SERVICE_ROOT / ".env")

logger = logging.getLogger(__name__)


class ExtractionConfigurationError(Exception):
    """Konfigurasi Ollama belum tersedia."""


class OllamaAPIError(Exception):
    """Permintaan ke Ollama gagal."""


class InvalidOllamaResponseError(Exception):
    """Respons Ollama tidak sesuai schema atau bukti."""


def _iter_evidence(result: ExtractionResponse) -> list[Evidence]:
    evidence: list[Evidence] = []

    for collection in (
        result.people,
        result.relationships,
        result.assets,
        result.reported_facts,
        result.interpretations,
    ):
        for item in collection:
            evidence.extend(item.evidence)

    for conflict in result.conflicts:
        evidence.extend(conflict.evidence_a)
        evidence.extend(conflict.evidence_b)

    return evidence


def _validate_evidence(
    result: ExtractionResponse,
    story: str,
) -> None:
    for item in _iter_evidence(result):
        if item.quote not in story:
            raise InvalidOllamaResponseError(
                "Kutipan tidak ditemukan dalam cerita pengguna."
            )


def _parse_response(response_data: dict[str, Any]) -> ExtractionResponse:
    content = response_data.get("message", {}).get("content")

    if not content:
        raise ValueError("Ollama tidak mengembalikan konten.")

    parsed = json.loads(content)
    return ExtractionResponse.model_validate(parsed)


def extract_story(story: str) -> ExtractionResponse:
    """Ekstrak informasi keluarga dan harta menggunakan Ollama."""

    base_url = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434",
    ).rstrip("/")

    model_name = os.getenv("OLLAMA_MODEL")

    if not model_name:
        raise ExtractionConfigurationError(
            "OLLAMA_MODEL belum dikonfigurasi pada .env."
        )

    url = f"{base_url}/api/chat"

    payload = {
        "model": model_name,
        "think": False,
        "messages": [
            {
                "role": "system",
                "content": EXTRACTION_SYSTEM_INSTRUCTION,
            },
            {
                "role": "user",
                "content": story,
            },
        ],
        "format": ExtractionResponse.model_json_schema(),
        "stream": False,
        "options": {
            "temperature": 0,
        },
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=300,
        )
        response.raise_for_status()
        response_data = response.json()

    except requests.RequestException as exc:
        logger.error(
            "Ollama request failed: %s",
            type(exc).__name__,
        )
        raise OllamaAPIError(
            "Permintaan ke Ollama gagal. Pastikan Ollama berjalan."
        ) from None

    try:
        result = _parse_response(response_data)
        _validate_evidence(result, story)
        return result

    except InvalidOllamaResponseError:
        raise

    except Exception as exc:
        logger.warning(
            "Ollama response validation failed: %s",
            type(exc).__name__,
        )
        raise InvalidOllamaResponseError(
            "Respons Ollama tidak sesuai dengan schema ekstraksi."
        ) from None
