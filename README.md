# 🎙️ VoiceSage

**VoiceSage** is an AI-powered voice study agent that listens to your questions, retrieves relevant study notes, and speaks back the answer using a natural voice.

## 🚀 Features
- **Speech-to-Text (ASR)**: Uses OpenAI **Whisper** (locally running 'tiny' model).
- **Vector Database (RAG)**: Uses **ChromaDB** to store and retrieve study notes.
- **LLM Reasoning**: Uses **Groq (LLaMA 3)** for fast, intelligent answers.
- **Text-to-Speech (TTS)**: Uses **ElevenLabs** for realistic voice response.
- **Auto-Config**: Automatically detects FFmpeg installation.

## 🛠️ Prerequisites
- **Python 3.8+**
- **FFmpeg**: Required for Whisper. 
  - Windows: `winget install ffmpeg` (The app attempts to auto-detect it).
- **API Keys**:
  - [Groq API Key](https://console.groq.com)
  - [ElevenLabs API Key](https://elevenlabs.io)

## 📦 Installation

1.  **Clone the repository** (or download files):
    ```bash
    git clone https://github.com/yourusername/voicesage.git
    cd voicesage
    ```

2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python -m venv .venv
    # Windows:
    .venv\Scripts\activate
    # Mac/Linux:
    source .venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment**:
    - Create a `.env` file in the root directory.
    - Add your keys:
      ```env
      GROQ_API_KEY=gsk_...
      ELEVENLABS_API_KEY=sk_...
      ```

## 🏃‍♂️ Usage

1.  **Start the Backend Server**:
    ```bash
    cd backend
    python main.py
    ```
    *Wait for "Whisper model loaded" and "Uvicorn running on..." logs.*

2.  **Open the Frontend**:
    - Open `frontend/index.html` in your web browser.
    - **Note**: For microphone permissions, use `localhost` or serve the file (e.g., via VS Code Live Server).

3.  **Interact**:
    - Click **🎤** to start recording.
    - Ask a question (e.g., *"What is the solar system?"*).
    - Click **⏹️** to stop.
    - Listen to the answer! 🔊

## 📂 Project Structure
```
voicesage/
├── backend/
│   ├── main.py          # FastAPI app & entry point
│   ├── asr.py           # Whisper transcription (w/ FFmpeg auto-detect)
│   ├── rag.py           # ChromaDB & Groq logic
│   └── tts.py           # ElevenLabs integration
├── frontend/
│   └── index.html       # Clean UI with MediaRecorder
├── knowledge/
│   └── study_notes.txt  # Source text for RAG
├── requirements.txt     # Python dependencies
└── .env                 # API Keys (Excluded from Git)
```

## 🔧 Troubleshooting

- **"FFmpeg not found"**: 
  - Install it: `winget install ffmpeg`.
  - Restart your terminal/IDE.
- **"ImportError: numpy"**: 
  - Run `pip install "numpy<2"`. (Already in requirements.txt).
- **"Connection Refused"**:
  - Ensure the backend is running on `127.0.0.1:8000`.
