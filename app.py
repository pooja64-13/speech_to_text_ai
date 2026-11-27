
import streamlit as st
import whisper
import tempfile
import os
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Speech-to-Text AI",
    page_icon="🎙️",
    layout="wide"
)

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fc;
}
.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}
.header {
    background: linear-gradient(120deg, #172b4d, #315b9c);
    padding: 30px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}
.header h1 {
    color: white;
}
.stButton > button {
    background-color: #315b9c;
    color: white;
    border-radius: 8px;
    width: 100%;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD WHISPER MODEL ----------------

@st.cache_resource
def load_model():
    return whisper.load_model("base")

# ---------------- HEADER ----------------

st.markdown("""
<div class="header">
    <h1>🎙️ Speech-to-Text AI</h1>
    <p>Convert your audio recordings into text using
    OpenAI Whisper.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("Speech AI")
    st.caption("AI-powered transcription")

    st.markdown("---")
    st.subheader("About the Project")
    st.write(
        "This application uses OpenAI Whisper "
        "to recognize speech and convert audio "
        "recordings into written text."
    )

    st.markdown("---")
    st.write("**Model:** Whisper Base")
    st.write("**Technology:** Python + Streamlit")
    st.write("**Task:** Speech Recognition")

# ---------------- AUDIO UPLOAD ----------------

st.subheader("Upload Audio")
st.write("Select an audio file to generate its transcription.")

uploaded_file = st.file_uploader(
    "Choose an audio file",
    type=["mp3", "wav", "m4a", "mpeg", "mpga", "ogg", "flac"]
)

if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    st.audio(uploaded_file)

    if st.button("🎧 Generate Transcription"):

        temp_path = None

        try:
            # Load the model
            with st.spinner("Loading Whisper AI model..."):
                model = load_model()

            # Save uploaded audio temporarily
            extension = Path(uploaded_file.name).suffix or ".mp3"

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=extension
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            # Transcribe audio
            with st.spinner("AI is processing your audio... Please wait."):

                result = model.transcribe(
                    temp_path,
                    fp16=False
                )

            transcription = result["text"].strip()
            language = result.get("language", "Unknown")

            if not transcription:
                st.warning("No speech could be detected in this audio.")
            else:
                # Save output
                output_dir = Path("output")
                output_dir.mkdir(exist_ok=True)

                output_path = output_dir / "transcription.txt"

                output_path.write_text(
                    transcription,
                    encoding="utf-8"
                )

                # Store result
                st.session_state["transcription"] = transcription
                st.session_state["language"] = language

                st.success("Transcription completed successfully!")

        except Exception as e:
            st.error(f"Transcription failed: {e}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

# ---------------- DISPLAY RESULTS ----------------

if "transcription" in st.session_state:

    st.markdown("---")
    st.subheader("📝 Transcription Results")

    st.info(
        f"Detected Language: {st.session_state['language']}"
    )

    st.text_area(
        "Generated Text",
        value=st.session_state["transcription"],
        height=220
    )

    st.download_button(
        label="⬇️ Download Transcription",
        data=st.session_state["transcription"],
        file_name="transcription.txt",
        mime="text/plain"
    )

    st.caption("Your transcription is also saved in output/transcription.txt.")

# ---------------- FOOTER ----------------

st.markdown("---")
st.caption("AI Speech-to-Text System | Codec Technologies Internship Project")
