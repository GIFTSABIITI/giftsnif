"""
Giftsnif is a rebranded entrypoint for Scapy's packet manipulation framework.

This wrapper keeps Scapy's underlying implementation while exposing it under
the `giftsnif` import path.
"""

from scapy import VERSION, __version__  # re-export for packaging/versioning

__all__ = [
    "VERSION",
    "__version__",
]

