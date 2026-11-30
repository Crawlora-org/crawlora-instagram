"""Typed Instagram client for the Crawlora hosted API."""

from .platform import InstagramClient, AsyncInstagramClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = InstagramClient
AsyncClient = AsyncInstagramClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Instagram'
PLATFORM = 'instagram'
CONTRACT_REVISION = 'sha256:ad69c904a7825f8e69e3ec981e59bc868db99a105e7b8d70b33b7e19870a9f18'

__all__ = [
    "InstagramClient", "AsyncInstagramClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
