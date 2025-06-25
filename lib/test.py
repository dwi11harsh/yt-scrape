import ops

video_url = ops.YTScrape("https://youtu.be/rAl-9HwD858?si=el3vvG3UU4sAxRvu")

playlist_url = ops.YTScrape("https://www.youtube.com/playlist?list=PLqbS7AVVErFiWDOAVrPt7aYmnuuOLYvOa")

channel_url = ops.YTScrape("https://www.youtube.com/@jonhoo")

video_url.check_url()

video_url.get_video_transcript()