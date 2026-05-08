from abc import ABC, abstractmethod

class CloudProvider(ABC):
    @abstractmethod
    def generate_cli(self, r_type: str, r_id: str, region: str) -> str:
        """Returns the CLI command to remediate a waste resource."""
        pass
