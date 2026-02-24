from langchain_ollama import ChatOllama

def load_model():
    model = ChatOllama(
        model="llama3.2:latest",
        temperature=0
    )
    return model