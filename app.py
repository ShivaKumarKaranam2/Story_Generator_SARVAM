# app.py

import os
import streamlit as st
from utils.db_utils import init_db, save_story, get_story_history
from utils.file_utils import save_text
from services.story_service import generate_story
from services.stt_service import transcribe
from services.tts_service import generate_tts
from services.text_preprocessing import translate_text, detect_language, transliterate_text
from utils.prompt_enhancer import enhance_prompt

# ----------------------
# Initialize DB
# ----------------------
init_db()

# ----------------------
# Streamlit page config
# ----------------------
st.set_page_config(
    page_title="Telugu Story Generator",
    layout="wide",
    page_icon="📖",
)

st.title("📖 Telugu Story Generator")
st.sidebar.header("User Login / Sign Up")

# ----------------------
# User authentication
# ----------------------
if "username" not in st.session_state:
    st.session_state.username = None

def login():
    username = st.text_input("Enter your username")
    if st.button("Login"):
        if username.strip() == "":
            st.error("Username cannot be empty")
        else:
            st.session_state.username = username.strip()
            st.success(f"Logged in as {username}")

if not st.session_state.username:
    login()
    st.stop()
else:
    st.sidebar.write(f"Logged in as: **{st.session_state.username}**")

# ----------------------
# Story Input
# ----------------------
st.header("Create a Story")
input_type = st.radio("Input type", ["Text", "Voice (Live Mic)"])

user_idea = ""

if input_type == "Text":
    user_idea = st.text_area("Enter your story idea here:", "")

elif input_type == "Voice (Live Mic)":
    from streamlit_mic_recorder import mic_recorder

    st.write("🎤 Record your idea:")
    audio_data = mic_recorder(
        start_prompt="Start Recording",
        stop_prompt="Stop Recording",
        just_once=True,
        use_container_width=True,
        format="wav",
    )
    if audio_data:
        with st.spinner("Transcribing audio..."):
            user_idea = transcribe(audio_data["bytes"])
        st.success("Transcription complete!")
        st.write(f"Your idea: {user_idea}")

# ----------------------
# Preprocess input (translate/transliterate if needed)
# ----------------------
if user_idea.strip() != "":
    detected_lang = detect_language(user_idea)
    if detected_lang != "te":  # Telugu language code
        st.info(f"Detected language: {detected_lang}. Translating to Telugu...")
        user_idea = translate_text(user_idea, target_lang="te")
    else:
        # Optional: normalize Telugu input (transliterate)
        user_idea = transliterate_text(user_idea)

# ----------------------
# Story Options
# ----------------------
genre = st.selectbox(
    "Select Story Genre",
    ["Children", "Adventure", "Horror", "Romance", "Fantasy", "Mystery"]
)
style = st.selectbox(
    "Select Story Style",
    ["Engaging and descriptive", "Humorous", "Emotional", "Simple and clear"]
)
length_minutes = st.slider("Story Length (minutes)", min_value=1, max_value=5, value=3)

# ----------------------
# Generate Story
# ----------------------
if st.button("Generate Story") and user_idea.strip() != "":
    with st.spinner("Generating story..."):
        # Enhance prompt
        prompt = enhance_prompt(user_idea, genre, style, length_minutes)
        story_text = generate_story(prompt, genre, length_minutes)

        # Save story text
        text_file_path = save_text(story_text, st.session_state.username)

        # Generate TTS
        audio_file_path = generate_tts(story_text, st.session_state.username)

        # Save to DB
        save_story(st.session_state.username, genre, style, story_text, audio_file_path)

    st.success("✅ Story generated successfully!")

    # Display story
    st.subheader("Your Story")
    st.write(story_text)

    # Display audio
    if audio_file_path and os.path.exists(audio_file_path):
        st.audio(audio_file_path)

# ----------------------
# Story History
# ----------------------
st.header("Your Story History")
history = get_story_history(st.session_state.username)

if history:
    for record in history:
        st.markdown(
            f"**Genre:** {record[1]} | **Style:** {record[2]} | **Created At:** {record[5]}"
        )
        st.write(record[3])
        if record[4] and os.path.exists(record[4]):
            st.audio(record[4])
        st.markdown("---")
else:
    st.info("No story history found.")
