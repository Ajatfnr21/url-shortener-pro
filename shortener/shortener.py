"""Core URL shortening functionality."""

import hashlib
import base62
from datetime import datetime
from typing import Dict, Optional

class URLShortener:
    """Shorten URLs with custom codes."""
    
    def __init__(self, base_url: str = "http://short.url"):
        self.base_url = base_url
        self.urls: Dict[str, Dict] = {}
        self.counter = 1000000
    
    def shorten(self, long_url: str, custom_code: Optional[str] = None) -> str:
        """Create short URL."""
        if custom_code:
            short_code = custom_code
        else:
            # Generate unique code
            self.counter += 1
            short_code = base62.encode(self.counter)
        
        self.urls[short_code] = {
            'long_url': long_url,
            'created_at': datetime.now().isoformat(),
            'clicks': 0,
            'last_access': None
        }
        
        return f"{self.base_url}/{short_code}"
    
    def expand(self, short_code: str) -> Optional[str]:
        """Expand short URL to original."""
        data = self.urls.get(short_code)
        if data:
            data['clicks'] += 1
            data['last_access'] = datetime.now().isoformat()
            return data['long_url']
        return None
    
    def get_stats(self, short_code: str) -> Optional[Dict]:
        """Get URL statistics."""
        return self.urls.get(short_code)
