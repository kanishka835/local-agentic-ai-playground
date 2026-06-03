"""
Stage 2 - Question-answering script.
Loads the pre-built ChromaDB index, takes user questions, retrieves the
most relevant chunks, and asks Llama 3.2 to answer based on them.
Run anytime after stage2_index.py has finished.
"""

from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate

INDEX_DIR = "chroma_db"

print("Loading the index...")
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_store = Chroma(persist_directory=INDEX_DIR, embedding_function=embeddings)
print("Index ready.\n")

llm = OllamaLLM(model="llama3.2:3b")

prompt_template = PromptTemplate.from_template(
    """You are an assistant answering questions based only on the provided context.
If the answer is not in the context, say \"I don't know based on the document.\"
Do not make up information.

Context:
{context}

Question: {question}

Answer:"""
)

print("Ask anything about the document. Type 'quit' to exit.\n")
while True:
    question = input("Q: ").strip()
    if question.lower() in ("quit", "exit", "q"):
        print("Goodbye.")
        break
    if not question:
        continue

    # Retrieve top 4 most relevant chunks
    docs = vector_store.similarity_search(question, k=4)
    context = "\n\n---\n\n".join(d.page_content for d in docs)

    # Build the prompt with retrieved context
    prompt = prompt_template.format(context=context, question=question)

    # Ask the LLM
    print("\nA:", end=" ", flush=True)
    response = llm.invoke(prompt)
    print(response)
    print("\n" + "-" * 60 + "\n")
