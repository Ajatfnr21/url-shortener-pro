"""Video transcoding for HLS/DASH."""

import subprocess
from pathlib import Path
from typing import List

class VideoTranscoder:
    """Transcode videos to multiple formats."""
    
    def __init__(self, ffmpeg_path: str = "ffmpeg"):
        self.ffmpeg = ffmpeg_path
    
    def transcode_hls(self, input_file: str, output_dir: str, qualities: List[dict] = None) -> str:
        """Transcode to HLS format."""
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=True)
        
        qualities = qualities or [
            {'name': '1080p', 'width': 1920, 'height': 1080, 'bitrate': '5000k'},
            {'name': '720p', 'width': 1280, 'height': 720, 'bitrate': '2500k'},
            {'name': '480p', 'width': 854, 'height': 480, 'bitrate': '1000k'},
        ]
        
        master_playlist = output / "master.m3u8"
        
        for q in qualities:
            variant = output / f"{q['name']}.m3u8"
            cmd = [
                self.ffmpeg,
                '-i', input_file,
                '-vf', f"scale=w={q['width']}:h={q['height']}:force_original_aspect_ratio=decrease",
                '-c:v', 'libx264',
                '-b:v', q['bitrate'],
                '-c:a', 'aac',
                '-b:a', '128k',
                '-f', 'hls',
                '-hls_time', '10',
                '-hls_playlist_type', 'vod',
                str(variant)
            ]
            subprocess.run(cmd, check=True)
        
        # Create master playlist
        playlist_content = "#EXTM3U\n"
        for q in qualities:
            playlist_content += f"#EXT-X-STREAM-INF:BANDWIDTH={q['bitrate'].replace('k', '000')},RESOLUTION={q['width']}x{q['height']}\n"
            playlist_content += f"{q['name']}.m3u8\n"
        
        master_playlist.write_text(playlist_content)
        return str(master_playlist)
    
    def transcode_dash(self, input_file: str, output_dir: str) -> str:
        """Transcode to DASH format."""
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=True)
        
        cmd = [
            self.ffmpeg,
            '-i', input_file,
            '-map', '0:v', '-map', '0:a',
            '-c:v', 'libx264', '-b:v', '5000k',
            '-c:a', 'aac', '-b:a', '128k',
            '-f', 'dash',
            str(output / "manifest.mpd")
        ]
        subprocess.run(cmd, check=True)
        return str(output / "manifest.mpd")
