import os
import json
import gradio as gr
from groq import Groq
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def transcribe(audio_path):
    with open(audio_path, "rb") as f:
        result = client.audio.transcriptions.create(
            model="whisper-large-v3",
            file=f
        )
    return result.text

def detect_intent(text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": """Classify the user's intent into one of:
- create_file
- write_code
- summarize
- general_chat

Respond ONLY with valid JSON like:
{"intent": "write_code", "details": "brief description"}"""},
            {"role": "user", "content": text}
        ]
    )
    raw = response.choices[0].message.content
    return json.loads(raw)

def execute_intent(intent_data, transcribed_text):
    intent = intent_data["intent"]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if intent == "create_file":
        filename = os.path.join(OUTPUT_DIR, f"file_{timestamp}.txt")
        with open(filename, "w") as f:
            f.write(f"Created by voice agent\nCommand: {transcribed_text}\n")
        return f"✅ File created: {filename}"

    elif intent == "write_code":
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a coding assistant. Write clean, working code. Return only the code, no explanation."},
                {"role": "user", "content": transcribed_text}
            ]
        )
        code = response.choices[0].message.content
        filename = os.path.join(OUTPUT_DIR, f"code_{timestamp}.py")
        with open(filename, "w") as f:
            f.write(code)
        return f"✅ Code written to {filename}:\n\n{code}"

    elif intent == "summarize":
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Summarize the following text concisely."},
                {"role": "user", "content": transcribed_text}
            ]
        )
        summary = response.choices[0].message.content
        filename = os.path.join(OUTPUT_DIR, f"summary_{timestamp}.txt")
        with open(filename, "w") as f:
            f.write(summary)
        return f"📝 Summary:\n\n{summary}"

    else:  # general_chat
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": transcribed_text}
            ]
        )
        return f"💬 {response.choices[0].message.content}"

def process_audio(audio):
    if audio is None:
        return "No audio provided", "", "", ""
    try:
        transcribed = transcribe(audio)
        intent_data = detect_intent(transcribed)
        result = execute_intent(intent_data, transcribed)
        return transcribed, intent_data["intent"], intent_data["details"], result
    except Exception as e:
        return f"Error: {e}", "", "", ""

with gr.Blocks(title="Voice AI Agent") as app:
    gr.Markdown("# 🎙️ Voice-Controlled Local AI Agent")
    audio_input = gr.Audio(type="filepath", label="Speak or upload audio")
    run_btn = gr.Button("▶ Run Agent", variant="primary")
    with gr.Row():
        transcribed_out = gr.Textbox(label="📝 Transcribed Text")
        intent_out = gr.Textbox(label="🎯 Detected Intent")
    details_out = gr.Textbox(label="🔍 Intent Details")
    result_out = gr.Textbox(label="✅ Result", lines=8)
    run_btn.click(process_audio, inputs=audio_input,
                  outputs=[transcribed_out, intent_out, details_out, result_out])

app.launch()