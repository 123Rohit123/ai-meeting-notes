import streamlit as st
import whisper
from openai import OpenAI
import tempfile
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Init
client = OpenAI()
model = whisper.load_model("base")

st.set_page_config(page_title="AI Meeting Notes", layout="wide")

st.title("AI Meeting Notes Generator")
st.markdown("Upload a meeting recording and get structured notes instantly.")

# ---------- PDF ----------
def generate_pdf(text):
    pdf_file = "meeting_notes.pdf"
    doc = SimpleDocTemplate(pdf_file)
    styles = getSampleStyleSheet()

    content = []
    for line in text.split("\n"):
        content.append(Paragraph(line, styles["Normal"]))
        content.append(Spacer(1, 10))

    doc.build(content)
    return pdf_file

# ---------- Session State ----------
if "processed" not in st.session_state:
    st.session_state.processed = False
    st.session_state.transcript = ""
    st.session_state.notes = ""

# ---------- Upload ----------
uploaded_file = st.file_uploader(
    "Upload audio file",
    type=["mp3", "wav", "m4a", "aiff"]
)

# ---------- Process only once ----------
if uploaded_file and not st.session_state.processed:
    with st.spinner("Processing... ⏳"):

        # Save file
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(uploaded_file.read())
            temp_path = tmp.name

        # Transcribe
        result = model.transcribe(temp_path)
        transcript = result["text"]

        # AI Notes
        prompt = f"""
        Convert this transcript into structured meeting notes.

        Include:
        - Summary
        - Key Points
        - Action Items

        Transcript:
        {transcript}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        notes = response.choices[0].message.content

        # Save results
        st.session_state.transcript = transcript
        st.session_state.notes = notes
        st.session_state.processed = True

# ---------- Display Results ----------
if st.session_state.processed:

    st.subheader("Transcript")
    st.write(st.session_state.transcript)

    st.subheader("Meeting Notes")
    st.write(st.session_state.notes)

    # PDF
    pdf_path = generate_pdf(st.session_state.notes)

    with open(pdf_path, "rb") as f:
        st.download_button(
            label="Download Meeting Notes (PDF)",
            data=f,
            file_name="meeting_notes.pdf",
            mime="application/pdf"
        )

    st.success("Done ✅")
