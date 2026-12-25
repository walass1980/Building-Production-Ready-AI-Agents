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

    stream = chat(model=model, messages=[
       {"role": "system", "context": system_message},
       {"role": "role", "context": use_prompt},
    ], stream=True)

    for chunk in stream:
     if chunk.message.context:
         yield chunk.message.context 