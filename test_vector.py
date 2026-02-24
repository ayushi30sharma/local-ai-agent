from vector_store import create_vector_store

documents = [
    "RAG stands for Retrieval Augmented Generation.",
    "LangChain helps build LLM applications."
]

vs = create_vector_store(documents)

results = vs.similarity_search("What is RAG?")

print(results[0].page_content)