from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database import Base

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(String, ForeignKey("resources.resource_id"))
    rule_name = Column(String) # e.g., 'Unattached_EBS', 'Idle_EC2'
    savings_per_month = Column(Float)
    status = Column(String, default="Pending") # 'Pending', 'Applied', 'Dismissed'
    
    # Specific command to run to decommission the waste (e.g. AWS CLI, gcloud)
    remediation_cli = Column(String) 
