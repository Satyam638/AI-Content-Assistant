from pydantic import BaseModel, Field


class ContentRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=200)
    keyword: str = Field(min_length=2,max_length=30)
    audience: str = Field(min_length=3, max_length=100)
    style: str = Field(default="Professional", min_length=3, max_length=50)


class RewriteRequest(BaseModel):
    content: str = Field(min_length=30)
    keyword:str
    style: str = Field(default="Professional")


class SummaryRequest(BaseModel):
    content: str = Field(min_length=20)


class ExplanationRequest(BaseModel):
    topic: str = Field(min_length=3)
    audience: str = Field(min_length=3)


class LinkedInRequest(BaseModel):
    topic: str = Field(min_length=3)
    style: str = Field(default="Professional")