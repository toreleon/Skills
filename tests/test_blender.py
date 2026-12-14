import ast
import math
from pathlib import Path
import runpy
import struct
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
Swing = runpy.run_path(str(SKILLS/'blender-interaction-animation/scripts/swing.py'))['Swing']
inspect = runpy.run_path(str(SKILLS/'blender-render-pipeline/scripts/encode.py'))['inspect']


class BellTests(unittest.TestCase):
    def test_motion_and_cue(self):
        s = Swing(stop=math.asin(.55/1.32))
        self.assertEqual(s.angle(18), 0)
        self.assertLess(s.angle(35), s.stop)
        self.assertAlmostEqual(1.32*math.sin(s.angle(36)), .55)
        self.assertEqual(s.sample_index(s.impact), 70000)
        self.assertEqual(s.sample_index(35, first=0), 70000)
        self.assertEqual(s.angle(50), s.stop)
        self.assertTrue(all(abs(s.angle(f)) <= s.stop for f in range(1,97)))
        self.assertLess(abs(s.angle(96)), .01)

    def test_cancel_partial_and_release(self):
        s = Swing()
        self.assertEqual(s.drive(-1), 0)
        self.assertEqual(s.drive(5), s.stop)
        self.assertEqual(s.settle(0, .47), s.drive(.47))
        self.assertAlmostEqual(s.settle(1e-6), s.stop, places=8)
        self.assertLess(s.settle(.5/s.frequency), 0)

    def test_invalid_hinge(self):
        for args in [dict(fps=0), dict(start=36), dict(release=30), dict(stop=0),
                     dict(damping=-1), dict(frequency=0)]:
            with self.assertRaises(ValueError):
                Swing(**args)

    def test_sequence_headers(self):
        prefix = b'\x89PNG\r\n\x1a\n\0\0\0\rIHDR'
        with TemporaryDirectory() as d:
            folder = Path(d)
            a, b = folder/'0001.png', folder/'0002.png'
            a.write_bytes(prefix + struct.pack('>II', 960, 540))
            with self.assertRaises(FileNotFoundError):
                inspect(folder, 1, 2)
            for broken in [b'broken', prefix + struct.pack('>II', 920, 540)]:
                b.write_bytes(broken)
                with self.assertRaises(ValueError):
                    inspect(folder, 1, 2)
            b.write_bytes(a.read_bytes())
            self.assertEqual(inspect(folder, 1, 2), (960, 540))
            a.write_bytes(prefix + struct.pack('>II', 959, 540))
            with self.assertRaises(ValueError):
                inspect(folder, 1, 1)

    def test_script_syntax(self):
        for script in [*SKILLS.glob('blender-*/scripts/*.py'),
                       *(ROOT/'examples/ferry-bell').glob('*.py')]:
            ast.parse(script.read_text(), filename=str(script))
