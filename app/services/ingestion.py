import pandas as pd
from sqlalchemy.orm import Session
from app.models.resource import Resource

def ingest_csv_to_db(db: Session, file_path: str):
    """
    Reads a CSV file containing mock resources and ingests them into the SQLite database.
    """
    df = pd.read_csv(file_path)
    
    # Clear existing data for a fresh run (optional, good for MVP)
    db.query(Resource).delete()
    db.commit()
    
    resources_to_add = []
    for _, row in df.iterrows():
        resource = Resource(
            cloud_provider=row['cloud_provider'],
            resource_type=row['resource_type'],
            resource_id=row['resource_id'],
            region=row['region'],
            status=row['status'],
            cost_per_month=row['cost_per_month'],
            metadata_json=row['metadata_json'],
            idle_days=row.get('idle_days', 0)
        )
        resources_to_add.append(resource)
        
    db.bulk_save_objects(resources_to_add)
    db.commit()
    return len(resources_to_add)
