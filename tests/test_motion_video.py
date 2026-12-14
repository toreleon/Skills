from pathlib import Path
from fractions import Fraction
import runpy
import unittest

media = runpy.run_path(str(Path(__file__).resolve().parents[1] /
    "skills/motion-video-production/scripts/check_media.py"))


class MediaTests(unittest.TestCase):
    def test_contact_boundaries(self):
        self.assertEqual(media["review_frames"](168, [0, 152, 167]), [0, 1, 151, 152, 153, 166, 167])
        with self.assertRaises(ValueError):
            media["review_frames"](168, [168])

    def test_media(self):
        video = dict(codec_type="video", avg_frame_rate="24/1", nb_read_frames="168",
                     width=1280, height=720)
        sound = dict(codec_type="audio", duration="7", start_time="0")
        args = (Fraction(24), 168, "1280x720", True)
        self.assertEqual(media["check"]([video, sound], *args), "1280x720")
        for streams in ([video], [video, dict(sound, start_time=".5")],
                        [dict(video, nb_read_frames=167), sound], [video, dict(sound, duration=6)]):
            with self.assertRaises(ValueError):
                media["check"](streams, *args)
