# 🎙️ WhisperMind: Voice-Controlled Local AI Agent

A voice-controlled AI agent that accepts audio input, transcribes it, detects intent, and executes actions locally, all through a clean web UI.

---

## 🧠 Architecture

```
Audio Input (mic or file)
        ↓
Speech-to-Text (Groq Whisper API)
        ↓
Intent Classification (Groq LLaMA 3.3-70b)
        ↓
Tool Execution (file creation / code generation / summarization / chat)
        ↓
Results displayed in Gradio UI
```

---

## ⚙️ Features

- 🎤 Accept audio via microphone or uploaded file (.wav, .mp3)
- 📝 Transcribe speech using **Whisper Large v3** (via Groq API)
- 🎯 Classify intent using **LLaMA 3.3-70b** (via Groq API)
- 🛠️ Execute actions based on intent:
  - **Create File** — creates a `.txt` file in the `output/` folder
  - **Write Code** — generates and saves a `.py` file in the `output/` folder
  - **Summarize** — summarizes the spoken text and saves it
  - **General Chat** — responds conversationally
- 🖥️ Clean Gradio web UI showing transcription, intent, and result

---

## 🚀 Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/voice-agent.git
cd voice-agent
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies
```bash
pip install gradio groq python-dotenv
```

### 4. Set up your API key
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key at [console.groq.com](https://console.groq.com)

### 5. Run the app
```bash
python agent.py
```
Then open **http://127.0.0.1:7860** in your browser.

---

## 🗂️ Project Structure

```
voice-agent/
├── agent.py        # Main application
├── .env            # API key (not committed to GitHub)
├── output/         # All generated files go here (safe zone)
└── README.md
```

---

## 🔧 Hardware & Model Choices

- **STT:** Groq Whisper Large v3 API — chosen over local HuggingFace Whisper because local hardware could not run the model efficiently enough for real-time use.
- **LLM:** Groq LLaMA 3.3-70b — chosen for its speed, free tier availability, and strong instruction-following for intent classification.

---

## 🛡️ Safety

All file creation and code generation is restricted to the `output/` folder to prevent accidental system overwrites.

---

## 📌 Example

**User says:** *"Create a Python file with a retry function"*

1. Whisper transcribes the audio to text
2. LLaMA detects intent: `write_code`
3. LLaMA generates the Python code
4. File saved to `output/code_20260415_010500.py`
5. UI displays the transcription, intent, and generated code

VIDEO DEMO: https://drive.google.com/file/d/12qi-p2e559K8AxOQ8wM-c7dIut3O6Vsf/view?usp=drivesdk
