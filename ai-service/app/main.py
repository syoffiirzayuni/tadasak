from fastapi import FastAPI, HTTPException, status

from app.schemas import ExtractionRequest, ExtractionResponse
from app.services.extraction import (
    ExtractionConfigurationError,
    OllamaAPIError,
    InvalidOllamaResponseError,
    extract_story,
)

app = FastAPI(
    title="PUSAKO.AI",
    description="Sistem AI untuk membantu pengolahan informasi Harto Pusako",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "API PUSAKO.AI berhasil dijalankan",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "pusako-ai",
    }


@app.post(
    "/api/v1/extraction",
    response_model=ExtractionResponse,
    tags=["Extraction"],
    summary="Ekstrak informasi keluarga dan harta",
    description=(
        "Mengubah cerita pengguna menjadi informasi terstruktur dengan "
        "kutipan bukti. Endpoint ini tidak memberikan keputusan hukum "
        "atau adat."
    ),
    responses={
        status.HTTP_422_UNPROCESSABLE_ENTITY: {
            "description": "Input cerita kosong atau tidak sesuai batas panjang."
        },
        status.HTTP_502_BAD_GATEWAY: {
            "description": "Ollama gagal atau memberikan respons tidak valid."
        },
        status.HTTP_503_SERVICE_UNAVAILABLE: {
            "description": "Konfigurasi Ollama belum tersedia."
        },
    },
)
def extract_information(request: ExtractionRequest) -> ExtractionResponse:
    try:
        return extract_story(request.story)

    except ExtractionConfigurationError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from None

    except (OllamaAPIError, InvalidOllamaResponseError) as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from None
