from io import BytesIO
import json
import wave

import pygame
from gtts import gTTS
from vosk import KaldiRecognizer, Model, SetLogLevel

from config import VOSK_MODEL_PATH
from ai.conversation import generate_answer
from event_states import playback_lock, vosk_lock

if not VOSK_MODEL_PATH.is_dir():
    raise FileNotFoundError(f"Vosk not dound at {VOSK_MODEL_PATH}")


SetLogLevel(-1)
vosk_model = Model(str(VOSK_MODEL_PATH))


def transcribe_voice_audio(audio_data):
    with wave.open(BytesIO(audio_data), "rb") as audio_file:
        channels = audio_file.getnchannels()
        sample_width = audio_file.getsampwidth()
        sample_rate = audio_file.getframerate()
        compression = audio_file.getcomptype()

        if channels != 1:
            raise ValueError(f"Expected mono audio, received {channels} channels")

        if sample_width != 2:
            raise ValueError(
                f"Expected 16-bit audio, received {sample_width * 8}-bit audio"
            )

        if compression != "NONE":
            raise ValueError("Expected uncompressed PCM WAV audio")

        audio_frames = audio_file.readframes(audio_file.getnframes())

    recognizer = KaldiRecognizer(vosk_model, sample_rate)
    recognizer.SetWords(False)

    with vosk_lock:
        recognizer.AcceptWaveform(audio_frames)
        result = json.loads(recognizer.FinalResult())

    return result.get("text", "").strip()


def process_voice_audio(audio_data):
    transcript = transcribe_voice_audio(audio_data)

    if not transcript:
        return {"status": "no_speech", "transcript": "", "answer": ""}

    print(f"[VOICE] Transcript: {transcript}", flush=True)
    result = generate_answer(transcript)
    answer = result["answer"]

    if answer:
        audio = BytesIO()
        gTTS(text=answer, lang="en").write_to_fp(audio)
        audio.seek(0)

        with playback_lock:
            pygame.mixer.music.load(audio, "mp3")
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(30)

            pygame.mixer.music.unload()

        audio.close()

    return {
        "status": "processed",
        "transcript": transcript,
        "answer": answer,
        "time to generate": result["generation_time"],
        "tokens": result["tokens"],
        "tk/s": result["tokens_per_second"],
    }
