"""CDN management for video distribution."""

from typing import Dict, List
from pathlib import Path

class CDNManager:
    """Manage CDN endpoints for video."""
    
    def __init__(self, cdn_base_url: str):
        self.base_url = cdn_base_url
        self.assets: Dict[str, str] = {}
    
    def register_asset(self, asset_id: str, local_path: str) -> str:
        """Register video asset with CDN."""
        cdn_url = f"{self.base_url}/videos/{asset_id}"
        self.assets[asset_id] = cdn_url
        return cdn_url
    
    def get_stream_url(self, asset_id: str, format: str = 'hls') -> str:
        """Get streaming URL."""
        base = self.assets.get(asset_id, '')
        if format == 'hls':
            return f"{base}/master.m3u8"
        elif format == 'dash':
            return f"{base}/manifest.mpd"
        return base
