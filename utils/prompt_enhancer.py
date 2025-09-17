
# Meta instructions for story generation
meta_instructions = (
    "You are an AI story generator designed to produce high-quality, "
    "engaging stories based on user input. Follow these rules strictly:\n"
    "1. Keep the story coherent, clear, and suitable for the chosen genre.\n"
    "2. Use the requested story style and tone.\n"
    "3. Make the story approximately the requested length.\n"
    "4. Avoid placeholder text; every element must be meaningful.\n"
    "5. Maintain consistency in characters, plot, and setting.\n"
    "6. Format the story in readable paragraphs.\n\n"
)


def enhance_prompt(user_input: str, genre: str = None, style: str = None, length_minutes: int = None) -> str:
    """
    Enhance the user's input prompt by adding context, style, genre, and length information.
    This creates a structured instruction for AI to generate more relevant and consistent output.

    Parameters:
    -----------
    user_input : str
        Original user-provided prompt or idea.
    genre : str, optional
        Genre of the story (e.g., Adventure, Romance, Horror).
    style : str, optional
        Style of the story (e.g., Humorous, Emotional, Descriptive).
    length_minutes : int, optional
        Approximate desired story length in minutes.

    Returns:
    --------
    str
        Enhanced prompt ready to be passed to the AI model.
    """

    details = f"Story idea: \"{user_input}\"\n"
    if genre:
        details += f"Genre: {genre}\n"
    if style:
        details += f"Style: {style}\n"
    if length_minutes:
        details += f"Approximate length: {length_minutes} minutes\n"

    prompt = (
        f"{meta_instructions}"
        f"{details}\n"
        "Task: Generate a complete story based on the above details. "
        "Return the story text only."
    )

    return prompt


def enhance_api_prompt(user_input: str, task_description: str = "") -> str:
    """
    Enhances prompts for API usage or technical tasks.
    Adds clarity, instructions, and context so AI can generate precise implementation instructions.

    Parameters:
    -----------
    user_input : str
        Original user instruction or requirement.
    task_description : str, optional
        Additional description of the task (e.g., "translate text using Sarvam API").

    Returns:
    --------
    str
        Enhanced technical/meta-prompt ready for AI usage.
    """
    prompt = (
        f"Task: {task_description}\n"
        f"Instruction/Requirement: {user_input}\n\n"
        "Guidelines for AI:\n"
        "- Follow Sarvam AI meta-prompt rules.\n"
        "- Use simplest and built-in SDK solutions wherever possible.\n"
        "- Provide production-ready code.\n"
        "- Do not use placeholder data.\n"
        "- Include comments and examples if relevant.\n"
    )
    return prompt


# ----------------------------
# Example Usage
# ----------------------------
if __name__ == "__main__":
    user_story = "A young girl discovers a magical book in her school library."
    enhanced = enhance_prompt(user_story, genre="Fantasy", style="Emotional", length_minutes=3)
    print("Enhanced Story Prompt:\n", enhanced)

    api_task = "Build a translator app that converts English to Kannada using Sarvam API."
    api_prompt = enhance_api_prompt("Translate text input in real-time", api_task)
    print("\nEnhanced API Prompt:\n", api_prompt)



