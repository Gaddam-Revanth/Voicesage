from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
import asr
import rag
import tts

app = FastAPI(title='VoiceSage API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
    expose_headers=['X-Question', 'X-Answer']
)

@app.post('/ask')
async def ask(audio: UploadFile = File(...)):
    print("Received audio file...")
    audio_bytes = await audio.read()
    
    # Step 1: ASR
    print("Transcribing...")
    question = asr.transcribe_audio(audio_bytes)
    print(f"Question: {question}")
    
    if not question:
        return Response(content=b"", media_type="audio/mpeg", headers={"X-Question": "", "X-Answer": "Could not understand audio."})

    # Step 2: RAG + LLM
    print("Querying agent...")
    answer = rag.query_agent(question)
    print(f"Answer: {answer}")
    
    # Step 3: TTS
    print("Generating speech...")
    audio_response = tts.text_to_speech(answer)
    
    return Response(
        content=audio_response,
        media_type='audio/mpeg',
        headers={
            'X-Question': question,
            # Start answering in header, careful with encoding if needed, 
            # but for simple text it should be fine.  
            # HTTP headers must be minimal, so we might truncate if too long.
            'X-Answer': answer.replace('\n', ' ')[:500] 
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
