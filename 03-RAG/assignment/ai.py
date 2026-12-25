from ollama import chat

model = "phi3:mini"

def generate_response_stream(user_prompt: str, context: str):
    """Stream a response from Ollama based on RAG context and user prompt."""
    system_message = (
        "You are helpful assistant. Answer the user's question using ONLY the context provided below." \
        "Do not add information beyong what is in the context. Keep your answer concise and closely aligned "
        "with the source material. If the context doesn't contain relevant information, say so.\n\n"
        f"Context:\n{context}"
    )