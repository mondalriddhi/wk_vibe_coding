from pydantic import BaseModel
from typing import Optional

class ResourceBase(BaseModel):
    cloud_provider: str
    resource_type: str
    resource_id: str
    region: str
    status: str
    cost_per_month: float
    metadata_json: Optional[str] = None
    idle_days: int = 0

class ResourceCreate(ResourceBase):
    pass

class ResourceOut(ResourceBase):
    id: int

    class Config:
        from_attributes = True
