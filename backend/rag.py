import os
import chromadb
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection('study_notes')

def load_knowledge_base():
    """
    Loads knowledge from ../knowledge/study_notes.txt into ChromaDB.
    """
    knowledge_path = os.path.join(os.path.dirname(__file__), '../knowledge/study_notes.txt')
    if not os.path.exists(knowledge_path):
        print(f"Warning: Knowledge base not found at {knowledge_path}")
        return

    with open(knowledge_path, 'r', encoding='utf-8') as f:
        content = f.read()

    chunks = [c.strip() for c in content.split('\n\n') if c.strip()]
    
    if not chunks:
        print("Warning: No knowledge chunks found.")
        return

    # Clear existing collection to avoid duplicates on reload
    try:
        existing_ids = collection.get()['ids']
        if existing_ids:
            collection.delete(ids=existing_ids)
    except Exception as e:
        print(f"Error clearing collection: {e}")

    collection.add(
        documents=chunks,
        ids=[f'chunk_{i}' for i in range(len(chunks))]
    )
    print(f'✅ Loaded {len(chunks)} chunks into ChromaDB')

def query_agent(question: str) -> str:
    """
    Queries the agent with a question using RAG.
    """
    # 1. Vector search
    results = collection.query(query_texts=[question], n_results=2)
    
    context = ""
    if results['documents'] and results['documents'][0]:
        context = '\n'.join(results['documents'][0])
    
    # 2. Ask LLM
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        return "Error: GROQ_API_KEY not found in environment."

    client = Groq(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model='llama3-8b-8192',
            messages=[
                {'role': 'system', 'content': 'You are VoiceSage, a friendly AI study tutor. Answer clearly using the provided context. Keep it under 3 sentences.'},
                {'role': 'user', 'content': f'Context:\n{context}\n\nQ: {question}'}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error querying Groq: {e}"

# Load knowledge base on import
load_knowledge_base()
