"""Pydantic request/response models used by routes."""
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    reply: str


class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=20000)
    style: str | None = None


class SummarizeResponse(BaseModel):
    summary: str


class ClassifyRequest(BaseModel):
    inputs: list[str]


class ClassifyResponse(BaseModel):
    classifications: list[dict]


class BatchSummarizeRequest(BaseModel):
    items: list[str]


class BatchSummarizeResponse(BaseModel):
    summaries: list[str]
