from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi

class YTScrape:
    def __init__(self, url=""):
        self.url = url
        self.query = ""     # will store video id for transcript fetching
        self.url_type = ""  # store url type

    def __str__(self):
        return f"Current URL: {self.url}"
    
    # video / playlist / channel
    def check_url_type(self):
        """Determine if URL is video, playlist, channel, or unknown"""
        if not self.url.startswith(('http://', 'https://')):
            self.url = 'https://' + self.url

        try:
            parsed_url=urlparse(self.url)
            netloc=parsed_url.netloc
            path=parsed_url.path.rstrip('/')
            query=parse_qs(parsed_url.query)

            # reset detection state
            self.url_type='unknown'

            if netloc not in ['www.youtube.com', 'youtube.com', 'youtu.be']:
                return self.url_type
            
            # Video detection
            if (netloc == 'youtu.be' and path) or (path in ['/watch', '/v'] and 'v' in query) or (path.startswith('/embed/')):
                self.url_type = "video"

            # Playlist detection
            elif 'list' in query and query['list'][0].strip():
                self.url_type = 'playlist'

            # Channel detection
            elif any(path.startswith(p) for p in ['/channel/', '/c/', '/user/', '/@']):
                self.url_type = "channel"

        except:
            print("Error parsing URL:", self.url)

        finally:
            return self.url_type

    def extract_video_id(self):
        """Extract video ID from URL and store in self.query"""
        if not self.url.startswith(('http://', 'https://')):
            self.url = 'https://' + self.url

        try:
            parsed_url=urlparse(self.url)
            netloc=parsed_url.netloc
            path=parsed_url.path.rstrip('/')
            query=parse_qs(parsed_url.query)

            self.query=''       # reset detection state

            # Short url format (youtu.be)
            if netloc == 'youtu.be' and path:
                self.query = path.split('/')[-1]

            # Standard watch URL
            elif path in ['/watch', '/v'] and 'v' in query:
                self.query = query['v'][0].strip()

            # embed URL format
            elif path.startswith('/embed/'):
                self.query = path.split('/')[2]
        except:
            print("Error parsing URL:", self.url)
        finally:
            return self.query

    def get_video_list_from_playlist(self):
        """Fetches all URLs of all the videos present in the YT playlist"""

    def get_video_list_from_channel(self):
        """Fetches all URLs of all the videos present in YT channel"""