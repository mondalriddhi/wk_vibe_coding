from .base import CloudProvider
from .aws import AWSProvider
from .gcp import GCPProvider
from .azure import AzureProvider

class ProviderFactory:
    _providers = {
        "aws": AWSProvider(),
        "gcp": GCPProvider(),
        "azure": AzureProvider(),
    }

    @staticmethod
    def get_provider(provider_name: str) -> CloudProvider:
        return ProviderFactory._providers.get(provider_name.lower())
