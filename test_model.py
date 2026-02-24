from model import load_model
from langchain_core.messages import SystemMessage, HumanMessage

model = load_model()

messages = [
    SystemMessage(content="You are a helpful AI research assistant."),
    HumanMessage(content="Explain Retrieval Augmented Generation (RAG) in AI")
]

response = model.invoke(messages)
print(response.content)
