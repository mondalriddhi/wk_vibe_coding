from .base import CloudProvider

class AWSProvider(CloudProvider):
    def generate_cli(self, r_type: str, r_id: str, region: str) -> str:
        if r_type == "ec2":
            return f"aws ec2 terminate-instances --instance-ids {r_id} --region {region}"
        elif r_type == "ebs":
            return f"aws ec2 delete-volume --volume-id {r_id} --region {region}"
        elif r_type == "rds":
            return f"aws rds delete-db-instance --db-instance-identifier {r_id} --skip-final-snapshot --region {region}"
        return f"# Manual intervention required for AWS {r_type} {r_id}"
