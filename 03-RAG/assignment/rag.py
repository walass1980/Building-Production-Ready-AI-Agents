from langchain_core.vectorstrores import InMemoryVectorStore
from langchain_ollama import OllamaEmbeddings
from langchanne_text_splitters import MarkDownTextSplitter
import os

model = "embeddinggemma"
vector_store_path = "vector_store_metadata.json"
threshold = 0.3

def long(msg: str):
    print(f"[LONG] {msg}")

def ingest(source_file: str = os)    

