# 🧠 AI Meeting Notes Generator

An AI-powered app that converts meeting audio into structured notes with summaries, key points, and action items.

---

## 🚀 Features

- 🎤 Audio → Text transcription (Whisper)
- 🧠 AI-generated meeting notes
- 📄 Clean structured output:
  - Summary
  - Key Points
  - Action Items
- 📥 Download notes as PDF
- ⚡ Simple and modern UI with Streamlit

---

## 🛠️ Tech Stack

- Python
- Streamlit
- OpenAI API
- Whisper (Speech-to-Text)
- ReportLab (PDF generation)

---

## ▶️ How to Run

```bash
git clone https://github.com/123Rohit123/ai-meeting-notes.git
cd ai-meeting-notes
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py