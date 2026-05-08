from sqlalchemy.orm import Session
from app.models.resource import Resource
from app.models.recommendation import Recommendation
from app.services.providers.factory import ProviderFactory

def run_optimizer(db: Session):
    """
    Scans the Resource table for waste and creates Recommendations.
    Rules:
    - stopped compute instances = waste (ONLY if idle_days > 90)
    - unattached disks = waste (ONLY if idle_days > 90)
    """
    # Clear old recommendations
    db.query(Recommendation).delete()
    db.commit()
    
    # Find unattached disks unused for > 90 days
    unattached_disks = db.query(Resource).filter(
        Resource.status == "unattached",
        Resource.idle_days > 90
    ).all()
    
    # Find stopped compute unused for > 90 days
    stopped_compute = db.query(Resource).filter(
        Resource.status == "stopped",
        Resource.idle_days > 90,
        Resource.resource_type.in_(["ec2", "compute_engine", "virtual_machine"])
    ).all()
    
    waste_resources = unattached_disks + stopped_compute
    
    recs = []
    for r in waste_resources:
        rule = "Unattached_Disk" if r.status == "unattached" else "Stopped_Compute"
        
        # Use Factory to get right provider logic
        provider = ProviderFactory.get_provider(r.cloud_provider)
        if provider:
            cli = provider.generate_cli(r.resource_type, r.resource_id, r.region)
        else:
            cli = f"# No provider implemented for {r.cloud_provider}"
        
        rec = Recommendation(
            resource_id=r.resource_id,
            rule_name=rule,
            savings_per_month=r.cost_per_month,
            status="Pending",
            remediation_cli=cli
        )
        recs.append(rec)
        
    if recs:
        db.bulk_save_objects(recs)
        db.commit()
        
    return len(recs)
