import base64
from copy import deepcopy
import json
from pathlib import Path
import runpy
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'skills'
CONTINUITY = ROOT / 'game-video-continuity'
video = runpy.run_path(str(CONTINUITY / 'scripts/check_sequence.py'))
art = runpy.run_path(str(ROOT / 'game-art-direction/scripts/study.py'))


class ShotPlan(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((CONTINUITY / 'references/sequence.json').read_text())
        self.shots = self.plan['shots']

    def test_example(self):
        self.assertEqual(video['audit'](self.plan), [])

    def test_lost_handoff_on_another_branch(self):
        self.shots['leave']['next'] = ['close']
        self.assertEqual(video['audit'](self.plan),
                         ['leave -> close: ticket jumps from ledger to right hand'])

    def test_costume_and_axis_change_in_shot(self):
        self.plan['states']['holding'].update(costume='winter', axis='river side')
        self.assertIn("lift: declared changes do not match ['axis', 'costume']",
                      video['audit'](self.plan))

    def test_bad_reference(self):
        self.shots['lift']['refs'].append('unavailable')
        with self.assertRaisesRegex(ValueError, 'unavailable'):
            video['audit'](self.plan)

    def test_state_cannot_lose_keys_when_camera_changes(self):
        del self.plan['states']['holding']['sound']
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            video['audit'](self.plan)

    def test_cycle_and_orphan(self):
        self.shots['leave']['next'] = ['wide']
        self.shots['unused'] = deepcopy(self.shots['lift'])
        self.assertEqual(video['audit'](self.plan), ['unreachable shot: unused'])

    def test_ambiguous_ids(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            json.loads('{"keeper":1,"keeper":2}', object_pairs_hook=video['distinct'])


class Study(unittest.TestCase):
    def test_input_labels(self):
        self.assertEqual(art['pairs'](['A=img=01.png']), {'A': 'img=01.png'})
        with self.assertRaises(ValueError):
            art['pairs'](['A=1', 'A=2'])

    def test_self_contained_and_escaped(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'dot.png'
            data = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aXh8AAAAASUVORK5CYII='
            path.write_bytes(base64.b64decode(data))
            page = art['build']('<script>bad</script>', {'a': path, 'b': path}, {'a': '"<&'})
            self.assertNotIn('<script>bad', page)
            self.assertIn('&quot;&lt;&amp;', page)
            self.assertEqual(page.count('data:image/png;base64,' + data), 2)
            self.assertNotIn(str(path), page)

    def test_refuse_nonimage(self):
        with self.assertRaisesRegex(ValueError, 'unsupported'):
            art['build']('Review', {'a': __file__, 'b': __file__}, {})
