from pydantic import BaseModel
from typing import Optional

class RecommendationBase(BaseModel):
    resource_id: str
    rule_name: str
    savings_per_month: float
    remediation_cli: str

class RecommendationCreate(RecommendationBase):
    pass

class RecommendationOut(RecommendationBase):
    id: int
    status: str

    class Config:
        from_attributes = True
