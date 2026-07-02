from typing import List
from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str
    content: str


class Recommendation(BaseModel):
    name: str
    url: str
    test_type: str


class ChatRequest(BaseModel):
    messages: List[Message]


class ChatResponse(BaseModel):
    reply: str

    recommendations: List[Recommendation] = Field(
        default_factory=list
    )

    end_of_conversation: bool