from pydantic import BaseModel
from model import load_model

class AnswerFormat(BaseModel):
    summary: str
    key_points: list[str]

def get_structured_response(query):
    model = load_model()
    structured_model = model.with_structured_output(AnswerFormat)
    return structured_model.invoke(query)