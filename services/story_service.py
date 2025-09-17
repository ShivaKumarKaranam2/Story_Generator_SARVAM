
import os
import logging
from dotenv import load_dotenv
from sarvamai import SarvamAI
from utils.prompt_enhancer import enhance_prompt

# Load environment variables
load_dotenv()
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize SarvamAI client
client = SarvamAI(api_subscription_key=SARVAM_API_KEY)


def generate_story(user_input: str, genre: str = "Children", style: str = "Engaging", length_minutes: int = 3) -> str:
    """
    Generate a story using SarvamAI Chat Completion API.

    Parameters:
        user_input (str): The raw idea or input from user.
        genre (str): Story genre.
        style (str): Story style.
        length_minutes (int): Approximate story length in minutes.

    Returns:
        str: Generated story text in Telugu.
    """
    try:
        # Build enhanced prompt
        prompt = enhance_prompt(user_input, genre=genre, style=style, length_minutes=length_minutes)

        # Call Sarvam chat completion API
        response = client.chat.completions.create(
            model="mayura:v1",  # text-generation capable model
            messages=[
                {"role": "system", "content": "You are a helpful Telugu story generator."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=800,
        )

        # Extract story safely
        story = response.choices[0].message["content"].strip()
        return story

    except Exception as e:
        logger.error(f"[StoryService Error] Failed to generate story: {e}")
        return "క్షమించండి! కథ సృష్టించడంలో సమస్య ఏర్పడింది."  # Telugu: "Sorry! There was a problem generating the story."
