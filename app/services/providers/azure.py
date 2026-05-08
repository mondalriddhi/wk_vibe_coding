from .base import CloudProvider

class AzureProvider(CloudProvider):
    def generate_cli(self, r_type: str, r_id: str, region: str) -> str:
        if r_type == "virtual_machine":
            return f"az vm delete --name {r_id} --resource-group default-rg --yes"
        elif r_type == "managed_disk":
            return f"az disk delete --name {r_id} --resource-group default-rg --yes"
        return f"# Manual intervention required for Azure {r_type} {r_id}"
