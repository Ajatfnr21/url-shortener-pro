"""URL analytics and QR code generation."""

import qrcode
from io import BytesIO
import base64
from typing import Dict

class Analytics:
    """Track and analyze URL usage."""
    
    def __init__(self, shortener):
        self.shortener = shortener
    
    def generate_qr(self, short_url: str) -> str:
        """Generate QR code for URL."""
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(short_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        
        return base64.b64encode(buffer.getvalue()).decode()
    
    def get_dashboard_data(self) -> Dict:
        """Get analytics dashboard data."""
        total_clicks = sum(u['clicks'] for u in self.shortener.urls.values())
        total_urls = len(self.shortener.urls)
        
        return {
            'total_urls': total_urls,
            'total_clicks': total_clicks,
            'top_urls': sorted(
                self.shortener.urls.items(),
                key=lambda x: x[1]['clicks'],
                reverse=True
            )[:10]
        }
