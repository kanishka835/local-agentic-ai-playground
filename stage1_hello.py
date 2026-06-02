from langchain_ollama import OllamaLLM

# Connect to the local LLM running in Ollama
llm = OllamaLLM(model="llama3.2:3b")

# Ask it something
prompt = "In one sentence, what is agentic AI?"
response = llm.invoke(prompt)

print("Question:", prompt)
print("Answer:  ", response)