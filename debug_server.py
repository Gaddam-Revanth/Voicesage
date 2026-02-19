import requests
import wave
import struct

# Create a dummy silent wav file
def create_dummy_wav(filename="dummy.wav"):
    with wave.open(filename, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(16000)
        # Write 1 second of silence
        data = struct.pack('<h', 0) * 16000
        f.writeframes(data)
    print(f"Created {filename}")

create_dummy_wav()

url = "http://127.0.0.1:8000/ask"
print(f"Sending request to {url}...")

try:
    with open("dummy.wav", 'rb') as f:
        files = {'audio': ('dummy.wav', f, 'audio/wav')}
        response = requests.post(url, files=files)
    
    print(f"Status Code: {response.status_code}")
    print(f"Headers: {response.headers}")
    print(f"Body: {response.text[:200]}") # Print first 200 chars

except Exception as e:
    print(f"❌ Connection failed: {e}")
