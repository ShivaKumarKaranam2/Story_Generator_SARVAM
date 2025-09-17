# services/tts_service.py

from sarvamai import SarvamAI
from sarvamai.play import save
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

# Initialize SarvamAI client
client = SarvamAI(api_subscription_key=SARVAM_API_KEY)


def generate_tts(text: str, speaker: str = "anushka", language_code: str = "te-IN",
                 pace: float = 1.0, pitch: float = 0.0, output_file: str = "story.wav") -> str:
    """
    Converts Telugu text into audio using SarvamAI TTS.

    Parameters:
        text (str): Text to convert into speech.
        speaker (str): Speaker voice name (default "anushka").
        language_code (str): Language code ("te-IN" for Telugu).
        pace (float): Speed of speech (default 1.0).
        pitch (float): Pitch adjustment (default 0.0).
        output_file (str): Path to save the generated audio.

    Returns:
        str: Path to the saved audio file.
    """
    try:
        audio = client.text_to_speech.convert(
            text=text,
            model="bulbul:v2",
            target_language_code=language_code,
            speaker=speaker,
            pace=pace,
            pitch=pitch,
            enable_preprocessing=True
        )

        # Save the audio locally
        save(audio, output_file)
        return output_file

    except Exception as e:
        print(f"Error generating TTS: {e}")
        return ""
