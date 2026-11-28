"""Typed Instagram client for the Crawlora hosted API."""

from .platform import InstagramClient, AsyncInstagramClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = InstagramClient
AsyncClient = AsyncInstagramClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Instagram'
PLATFORM = 'instagram'
CONTRACT_REVISION = 'sha256:1183497cbe539687b724491aab17b4b502d41f588e815986b0b0055f4d091128'

__all__ = [
    "InstagramClient", "AsyncInstagramClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
