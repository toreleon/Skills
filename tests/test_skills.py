import json
from pathlib import Path
import re
import runpy
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PROGRESSION = SKILLS / "puzzle-progression-audit"
ART = SKILLS / "scene-asset-design"
audit = runpy.run_path(str(PROGRESSION / "scripts/check.py"))["audit"]
overlay = runpy.run_path(str(ART / "scripts/overlay.py"))["overlay"]


class Packaging(unittest.TestCase):
    def test_package_contract(self):
        for folder in SKILLS.iterdir():
            if not folder.is_dir():
                continue
            with self.subTest(skill=folder.name):
                source = (folder / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(source.startswith("---\n"))
                header = source.split("---\n", 2)[1]
                self.assertIn(f"name: {folder.name}\n", header)
                self.assertRegex(header, r"description: .{40,}")
                interface = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn(f"${folder.name} ", interface)
                self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")

    def test_links(self):
        for doc in [ROOT / "README.md", *SKILLS.rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((doc.parent / link.split("#")[0]).is_file(), link)


class Progression(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((PROGRESSION / "references/tide.json").read_text())

    def test_two_endings(self):
        result = audit(self.model)
        self.assertEqual(result[0], "Reachable states: 12")
        self.assertEqual(len(result), 3)
        self.assertTrue(result[1].endswith("protect"))
        self.assertTrue(result[2].endswith("sign"))

    def test_wrong_item_trap_with_loop(self):
        self.model["actions"].extend([
            {"id": "waste", "remove": ["cord"], "add": ["lost"]},
            {"id": "wait", "requires": ["lost"], "add": ["dark"]},
            {"id": "wake", "remove": ["dark"]},
        ])
        self.model["actions"][0]["forbids"].append("lost")
        self.assertIn("trapped states, first via take-cord -> waste", "\n".join(audit(self.model)))

    def test_missing_prerequisite(self):
        self.model["actions"][-1]["requires"].append("missing")
        self.assertIn("FAIL unreachable ending: anonymous", audit(self.model))

    def test_exclusive(self):
        self.model["initial"] = ["cord", "open"]
        self.assertIn("FAIL conflict", audit(self.model)[0])

    def test_does_not_claim_success_on_partial_search(self):
        with self.assertRaisesRegex(ValueError, "limit"):
            audit(self.model, limit=2)

    def test_invalid_rules(self):
        self.model["actions"][1]["require"] = ["typo"]
        with self.assertRaises(ValueError):
            audit(self.model)


class Geometry(unittest.TestCase):
    def setUp(self):
        self.scene = json.loads((ART / "references/shutter.json").read_text())

    def test_geometry(self):
        self.scene["zones"][0]["id"] = "ring & wire"
        root = ET.fromstring(overlay(self.scene))
        self.assertEqual(root.get("viewBox"), "0 0 1600 900")
        self.assertEqual(len(root), 2)
        self.assertEqual(root[0][2].text, "ring & wire")
        self.assertEqual(root[0][1].get("d"), "M487.0 324.0h18M496.0 315.0v18")

    def test_bad_anchor(self):
        for point in ([0, 1], [99, 101], ["5", 7]):
            with self.subTest(point=point), self.assertRaises(ValueError):
                self.scene["zones"][0]["anchor"] = point
                overlay(self.scene)

    def test_bad_polygon(self):
        self.scene["zones"][0]["polygon"] = [[1, 1], [2, 2], [3, 3]]
        with self.assertRaises(ValueError):
            overlay(self.scene)
