# services/stt_service.py

import asyncio
import base64
from sarvamai import AsyncSarvamAI
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

async def transcribe_live(audio_file, language_code: str = "te-IN") -> str:
    """
    Transcribes live/streaming audio to text using SarvamAI.

    Parameters:
        audio_file: Uploaded file-like object (from Streamlit file_uploader)
        language_code (str): Language code for transcription, default "te-IN"

    Returns:
        str: Transcribed text
    """
    try:
        # Initialize async SarvamAI client
        client = AsyncSarvamAI(api_subscription_key=SARVAM_API_KEY)

        # Read and encode audio file as base64
        audio_bytes = audio_file.read()
        audio_data = base64.b64encode(audio_bytes).decode("utf-8")

        # Connect to streaming transcription
        async with client.speech_to_text_streaming.connect(language_code=language_code) as ws:
            # Send audio
            await ws.transcribe(audio=audio_data)
            print("[STT Debug] Audio sent for transcription")

            # Receive transcription
            resp = await ws.recv()
            print(f"[STT Debug] Received response: {resp}")

        # Extract text from response
        if isinstance(resp, dict) and "text" in resp:
            return resp["text"]
        elif isinstance(resp, str):
            return resp
        else:
            return str(resp)

    except Exception as e:
        print(f"[STT Service Error] Failed to transcribe: {e}")
        return ""
        

def transcribe(audio_file, language_code: str = "te-IN") -> str:
    """
    Wrapper to run async transcription in sync context (e.g., Streamlit).

    Parameters:
        audio_file: Uploaded file-like object
        language_code (str): Language code for transcription

    Returns:
        str: Transcribed text
    """
    return asyncio.run(transcribe_live(audio_file, language_code))
