import asyncio

from fastapi import APIRouter, Header, HTTPException, Request

from api.auth import authenticate
from ai.voice import process_voice_audio

router = APIRouter()


@router.post("/voice")
async def receive_voice(request: Request, x_api_key: str = Header(...)):
    authenticate(x_api_key)
    audio_data = await request.body()

    if not audio_data or len(audio_data) > 15_000_000:
        raise HTTPException(status_code=400, detail="omitted audio due to size")

    if (
        len(audio_data) < 12
        or not audio_data.startswith(b"RIFF")
        or audio_data[8:12] != b"WAVE"
    ):
        raise HTTPException(status_code=400, detail="WAV required")

    try:
        return await asyncio.to_thread(process_voice_audio, audio_data)
    except Exception as error:
        print(f"[VOICE] Processing failed: {error}")
        raise HTTPException(status_code=500, detail="process failed")


# ln 21-25 is AI gen. so it conditional on ln 16.
