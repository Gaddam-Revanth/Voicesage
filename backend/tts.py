import os
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()

def text_to_speech(text: str) -> bytes:
    """
    Converts text to speech using ElevenLabs API.
    """
    api_key = os.getenv('ELEVENLABS_API_KEY')
    if not api_key:
        print("Error: ELEVENLABS_API_KEY not found.")
        return b""

    client = ElevenLabs(api_key=api_key)

    try:
        audio = client.text_to_speech.convert(
            voice_id='JBFqnCBsd6RMkjVDRZzb',   # 'George' voice
            text=text,
            model_id='eleven_multilingual_v2',
            output_format='mp3_44100_128'
        )
        return b''.join(audio)
    except Exception as e:
        print(f"Error in TTS: {e}")
        return b""
