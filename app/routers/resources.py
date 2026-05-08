from fastapi import APIRouter, Depends, HTTPException, Security
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.resource import Resource
from app.models.recommendation import Recommendation
from app.schemas.resource import ResourceOut
from app.schemas.recommendation import RecommendationOut
from app.services.ingestion import ingest_csv_to_db
from app.services.optimizer import run_optimizer
from app.core.security import verify_api_key

router = APIRouter()

@router.post("/ingest", summary="Ingest mock CSV data")
def ingest_data(db: Session = Depends(get_db)):
    try:
        count = ingest_csv_to_db(db, "data/mock_resources.csv")
        return {"message": f"Successfully ingested {count} resources."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/resources", response_model=List[ResourceOut], summary="Get all resources")
def get_resources(skip: int = 0, limit: int = 200, db: Session = Depends(get_db)):
    return db.query(Resource).offset(skip).limit(limit).all()

@router.post("/optimize", summary="Run the cost optimizer")
def optimize_costs(db: Session = Depends(get_db)):
    count = run_optimizer(db)
    return {"message": f"Optimization complete. Generated {count} recommendations."}

@router.get("/recommendations", response_model=List[RecommendationOut], summary="Get all recommendations")
def get_recommendations(db: Session = Depends(get_db)):
    return db.query(Recommendation).filter(Recommendation.status == "Pending").all()

@router.post("/remediate/{recommendation_id}", summary="Apply a remediation action")
def remediate_action(
    recommendation_id: int, 
    db: Session = Depends(get_db),
    api_key: str = Security(verify_api_key) # V2 update: Secure this endpoint
):
    rec = db.query(Recommendation).filter(Recommendation.id == recommendation_id).first()
    if not rec:
        raise HTTPException(status_code=404, detail="Recommendation not found")
        
    if rec.status == "Applied":
        raise HTTPException(status_code=400, detail="Already applied")
        
    # Mark as applied
    rec.status = "Applied"
    
    # Simulate decommissioning
    res = db.query(Resource).filter(Resource.resource_id == rec.resource_id).first()
    if res:
        res.status = "terminated"
        
    db.commit()
    return {"message": "Remediation applied successfully", "command_executed": rec.remediation_cli}
