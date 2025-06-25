from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi

class YTScrape:
    def __init__(self, url=""):
        self.url = url
        self.query = ""

    def __str__(self):
        return f"Current URL: {self.url}"

    def check_url(self):
        if not self.url.startswith(('http://', 'https://')):
            self.url = 'https://' + self.url

        # Parse the url
        parsed = urlparse(self.url)
        netloc = parsed.netloc
        path = parsed.path.rstrip('/')

        # if this doesn't work remove youtu.be
        if netloc not in ['www.youtube.com', 'youtube.com', 'youtu.be']:
            return 'unknown'
        
        query = parse_qs(parsed.query)

        self.query = query

        # Video detection
        if (netloc == 'youtu.be' and path) or \
        (path in ['/watch', '/v'] and 'v' in query and query['v'][0].strip()) or \
        (path.startswith('/embed/') and path.split('/')[2]):
            return 'video'

        # Playlist detection (query parameter takes priority)
        if 'list' in query and query['list'][0].strip():
            return 'playlist'
        
        # Channel detection
        if any(path.startswith(p) for p in ['/channel/', '/c/', '/user/', '/@']):
            return 'channel'
        
        return 'unknown'
    
    def get_video_transcript(self):
        ytt_api = YouTubeTranscriptApi()
        raw_transcript = ytt_api.get_transcript("_I8_-u9xAeo")
        print(f"Raw Transcript: {raw_transcript}")