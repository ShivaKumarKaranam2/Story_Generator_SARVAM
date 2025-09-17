# services/text_preprocessing.py

import os
import logging
from dotenv import load_dotenv
from sarvamai import SarvamAI

# Setup logging (only visible if debug is enabled)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load API key
load_dotenv()
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

# Initialize SarvamAI client
client = SarvamAI(api_subscription_key=SARVAM_API_KEY)


def detect_language(text: str) -> dict:
    """
    Detects the language of the input text.

    Parameters:
        text (str): Input text

    Returns:
        dict: { "language_code": str, "script_code": str }
    """
    try:
        response = client.text.identify_language(input=text)
        return {
            "language_code": response.language_code,
            "script_code": response.script_code
        }
    except Exception as e:
        logger.error(f"[TextPreprocessing] Language detection failed: {e}")
        return {"language_code": "unknown", "script_code": "unknown"}


def translate_text(text: str, target_lang: str = "te-IN", source_lang: str = None) -> str:
    """
    Translates text to the target language.

    Parameters:
        text (str): Input text
        target_lang (str): Target language code (default Telugu)
        source_lang (str): Optional source language code

    Returns:
        str: Translated text
    """
    try:
        response = client.text.translate(
            input=text,
            source_language_code=source_lang if source_lang else "auto",
            target_language_code=target_lang,
            model="mayura:v1",
            enable_preprocessing=True,
            output_script="fully-native",
            numerals_format="native"
        )
        return response.translations[0].text if hasattr(response, "translations") else str(response)
    except Exception as e:
        logger.error(f"[TextPreprocessing] Translation failed: {e}")
        return text  # Return original text if translation fails


def transliterate_text(text: str, source_lang: str, target_lang: str, spoken_form: bool = True) -> str:
    """
    Transliterate text from source language/script to target language/script.

    Parameters:
        text (str): Input text
        source_lang (str): Source language code
        target_lang (str): Target language code
        spoken_form (bool): Convert to spoken form if True

    Returns:
        str: Transliteration of input text
    """
    try:
        response = client.text.transliterate(
            input=text,
            source_language_code=source_lang,
            target_language_code=target_lang,
            spoken_form=spoken_form
        )
        return str(response)
    except Exception as e:
        logger.error(f"[TextPreprocessing] Transliteration failed: {e}")
        return text
