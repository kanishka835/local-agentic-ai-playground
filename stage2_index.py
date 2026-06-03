"""
Stage 2 - Indexing script.
Reads document.pdf, splits it into chunks, embeds each chunk with a local
embedding model, and stores the result in a local ChromaDB folder.
Run this ONCE per document. Re-running rebuilds the index from scratch.
"""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import shutil
import os

PDF_PATH = "document.pdf"
INDEX_DIR = "chroma_db"

print("Step 1: Loading the PDF...")
loader = PyPDFLoader(PDF_PATH)
pages = loader.load()
print(f"   Loaded {len(pages)} pages from {PDF_PATH}")

print("Step 2: Splitting into chunks...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = splitter.split_documents(pages)
print(f"   Created {len(chunks)} chunks")

print("Step 3: Initialising the embedding model...")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

if os.path.exists(INDEX_DIR):
    print(f"   Removing existing index at {INDEX_DIR}...")
    shutil.rmtree(INDEX_DIR)

print("Step 4: Embedding chunks and storing in ChromaDB (this can take a few minutes)...")
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=INDEX_DIR,
)

print(f"\nDone. Index saved to ./{INDEX_DIR}/")
print(f"   {len(chunks)} chunks ready to query.")
