import unittest

from youtube_cli import browser, downloader


class VideoUrls(unittest.TestCase):
    def test_supported_links_agree(self):
        for url in (
            "https://youtu.be/abc_123-XYZ?t=25",
            "https://m.youtube.com/watch?v=abc_123-XYZ&list=1",
            "https://www.youtube.com/live/abc_123-XYZ?si=1",
            "https://youtube.com/shorts/abc_123-XYZ",
            "https://www.youtube-nocookie.com/embed/abc_123-XYZ",
        ):
            with self.subTest(url=url):
                self.assertEqual(downloader.video_id_from_url(url), "abc_123-XYZ")
                self.assertEqual(browser.normalize_youtube_url(url),
                                 "https://www.youtube.com/watch?v=abc_123-XYZ")

    def test_unrelated_links_are_left_alone(self):
        for url in ("https://notyoutube.com/watch?v=123", "https://youtu.be/a/b",
                    "https://youtube.com/live/", "https://youtube.com/watch?v="):
            with self.subTest(url=url):
                self.assertEqual(browser.normalize_youtube_url(url), url)
                with self.assertRaises(ValueError):
                    downloader.video_id_from_url(url)
