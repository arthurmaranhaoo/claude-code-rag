from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class DocLink(BaseModel):
    label: str
    url: str


class Solution(BaseModel):
    name: str
    summary: str


class ProductBase(BaseModel):
    name: str
    bu: str
    markets: List[str]
    horizons: List[str]
    brief_description: str
    market_segments: List[str]
    responsible: str
    responsible_email: Optional[str] = None
    problem_solved: Optional[str] = None
    use_cases: List[str]
    solutions: List[dict]
    doc_links: List[dict]
    tags: List[str]


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage] = []
    product_id: Optional[int] = None


class ChatResponse(BaseModel):
    response: str
    sources: List[str] = []
