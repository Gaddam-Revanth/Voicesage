import whisper
import tempfile
import os

import shutil

print("Loading Whisper model...")

def ensure_ffmpeg_in_path():
    """
    Attempts to find ffmpeg and add it to PATH if not present.
    """
    if shutil.which("ffmpeg"):
        print("✅ FFmpeg found in PATH.")
        return

    print("⚠️ FFmpeg not found in PATH. Searching common locations...")
    
    # Common locations where winget/chocolatey/scoop might install ffmpeg
    common_paths = [
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages"),
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Links"),
        os.path.expandvars(r"%LOCALAPPDATA%\Programs\Common\Microsoft\WinGet\Packages"),
        r"C:\ffmpeg\bin",
        r"C:\Program Files\ffmpeg\bin",
    ]
    
    found_path = None
    
    # 1. Check direct paths
    for base_path in common_paths:
        if not os.path.exists(base_path):
            continue
            
        # Check standard bin folders
        possible_bin = os.path.join(base_path, "ffmpeg.exe") 
        if os.path.exists(possible_bin):
            found_path = os.path.dirname(possible_bin)
            break
            
        # Recursive search in specific directories (max depth 3 to avoid slow start)
        for root, dirs, files in os.walk(base_path):
            if "ffmpeg.exe" in files:
                found_path = root
                break
        if found_path:
            break
            
    if found_path:
        print(f"✅ Found FFmpeg at: {found_path}")
        os.environ["PATH"] += os.pathsep + found_path
    else:
        print("❌ Could not find FFmpeg. Audio processing will likely fail.")

ensure_ffmpeg_in_path()

model = whisper.load_model('tiny')

print("Whisper model loaded.")

def transcribe_audio(audio_bytes: bytes) -> str:
    """
    Transcribes audio bytes to text using OpenAI Whisper.
    """
    with tempfile.NamedTemporaryFile(suffix='.webm', delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name

    try:
        result = model.transcribe(tmp_path)
        return result['text'].strip()
    except Exception as e:
        print(f"Error extracting text: {e}")
        return ""
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
