from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    cloud_provider = Column(String, index=True) # e.g., 'aws', 'gcp', 'azure'
    resource_type = Column(String, index=True)  # e.g., 'ec2', 'ebs'
    resource_id = Column(String, unique=True, index=True)
    region = Column(String)
    status = Column(String) # 'running', 'stopped', 'terminated'
    cost_per_month = Column(Float)
    metadata_json = Column(String) # JSON string of extra details
    idle_days = Column(Integer, default=0) # V2 update
