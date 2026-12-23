"""Offline checks for retrieval, generated files and cross-topic references."""

import json
import re
import subprocess
import sys
import unittest

import kb


def run_cli(*args):
    return subprocess.check_output([sys.executable, str(kb.BASE / "kb.py"), *args], text=True)


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = kb.load()

    def test_search_by_task(self):
        examples = {
            "walking sprite": "characters",
            "sprite jitter": "characters",
            "pixel water": "layers",
            "3D water": "water",
            "tile seam": "scenes",
            "Tiled collision": "tilemap-import",
            "Three.js GLB": "asset-import",
            "3D rigging": "retarget",
            "footsteps": "footsteps",
            "game sound effects": "sound-pass",
            "Mirli MCP": "mirli",
            "audio clipping": "audio-qa",
            "background music": "music-loops",
            "sync sound VFX": "impact-sync",
            "impact and feedback": "game-feel",
            "hitstop": "combat-timing",
            "coyote time": "input-grace",
            "game UI reference": "opengame",
            "menu to HUD": "menu-to-hud",
            "menu focus": "menu-focus",
            "camera shake": "hit-vfx",
            "squash and stretch": "motion-weight",
            "A*": "red-blob-games",
            "save new article": "capture",
        }
        for task, expected in examples.items():
            with self.subTest(task=task):
                self.assertEqual(kb.search(self.data.values(), task)[0]["id"], expected)

    def test_compact_results(self):
        hits = json.loads(run_cli("find", "--tech", "godot", "--json"))
        self.assertEqual(len(hits), 3)
        for hit in hits:
            self.assertIn("Godot", self.data[hit["id"]]["tech"])
            self.assertFalse({"markdown", "detail", "prompt", "search"} & hit.keys())
        result = run_cli("find", "walk", "--topic", "2d-pixel", "--kind", "prompt")
        self.assertEqual(result.split()[0], "sprite-prompt")
        self.assertEqual(run_cli("find", "--topic", "3d", "--tech", "Tiled", "--json").strip(), "[]")

    def test_extracts(self):
        text = run_cli("get", "characters", "--section", "motion")
        self.assertIn("Feet slide", text)
        self.assertNotIn("## Run the pilot", text)
        for item in self.data.values():
            if item["kind"] == "Prompt":
                self.assertEqual(run_cli("get", item["id"], "--prompt").rstrip(), item["prompt"])

    def test_generated_files(self):
        run_cli("build", "--check")
        html = (kb.BASE / "Field-guide.html").read_text()
        records = json.loads(re.search(r"^const entries=(.*);$", html, re.MULTILINE)[1])
        self.assertEqual([r["id"] for r in records], list(self.data))
        for record in records:
            for target in re.findall(r'href="#([^"]+)"', record["html"]):
                self.assertTrue(target in self.data or target == "index", target)


if __name__ == "__main__":
    unittest.main()
