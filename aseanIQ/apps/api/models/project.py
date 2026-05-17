from sqlalchemy import Column, String, Float, DateTime
from database import Base
import uuid

class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_name = Column(String)
    country = Column(String)
    province = Column(String)
    city = Column(String)
    address = Column(String)
    budget_usd = Column(Float)
    lifecycle_stage = Column(String)
    created_at = Column(DateTime)
