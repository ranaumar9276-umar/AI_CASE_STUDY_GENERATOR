from pydantic import BaseModel, HttpUrl, Field, validator
from typing import Optional

class CaseStudyCreate(BaseModel):
    github_url: HttpUrl
    project_description: str = Field(..., min_length=10, max_length=1000)

    @validator('github_url')
    def check_github_url(cls, v):
        url_str = str(v)
        if 'github.com' not in url_str:
            raise ValueError('URL must be a valid GitHub repository URL')
        return url_str

class CaseStudyResponse(BaseModel):
    id: int
    project_title: str
    github_url: str
    project_description: str
    generated_case_study: Optional[str] = None
    created_at: str

    class Config:
        from_attributes = True