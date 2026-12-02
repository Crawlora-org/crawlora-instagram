"""Typed Instagram client for the Crawlora hosted API."""

from .platform import InstagramClient, AsyncInstagramClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = InstagramClient
AsyncClient = AsyncInstagramClient
__version__ = '0.3.0'
DISPLAY_NAME = 'Instagram'
PLATFORM = 'instagram'
CONTRACT_REVISION = 'sha256:7aabfe34e9bf46310b5eed6ecca489f2ebe30955fb125b32cfb295c34d46da97'

__all__ = [
    "InstagramClient", "AsyncInstagramClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
