from sqlalchemy import Column, Integer, String, Text, DateTime, func
from app.database.session import Base

class CaseStudy(Base):
    __tablename__ = "case_studies"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=True)
    project_title = Column(String(255), nullable=False)
    github_url = Column(String(500), nullable=False)
    project_description = Column(Text, nullable=False)
    generated_case_study = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())