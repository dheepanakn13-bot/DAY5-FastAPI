
from pydantic import BaseModel


class Student(BaseModel):
    id: int
    name: str
    dept: str


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str
