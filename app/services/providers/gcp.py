from .base import CloudProvider

class GCPProvider(CloudProvider):
    def generate_cli(self, r_type: str, r_id: str, region: str) -> str:
        if r_type == "compute_engine":
            return f"gcloud compute instances delete {r_id} --zone {region} --quiet"
        elif r_type == "persistent_disk":
            return f"gcloud compute disks delete {r_id} --zone {region} --quiet"
        elif r_type == "cloud_sql":
            return f"gcloud sql instances delete {r_id} --quiet"
        return f"# Manual intervention required for GCP {r_type} {r_id}"
