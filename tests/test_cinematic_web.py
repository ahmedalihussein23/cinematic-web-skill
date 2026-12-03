import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import cinematic_web


class CinematicWebTests(unittest.TestCase):
    def manifest(self):
        return {"title":"<Launch>","summary":"A real product story","scenes":[{"id":"first-scene","heading":"One idea","body":"Details","href":"#first-scene","action":"Read"}]}

    def test_render_keeps_semantic_navigation_and_reduced_motion(self):
        page = cinematic_web.render(self.manifest())
        self.assertIn('<main id="story">', page)
        self.assertIn('href="#first-scene"', page)
        self.assertIn("prefers-reduced-motion:reduce", page.replace(" ", ""))
        self.assertIn("IntersectionObserver", page)

    def test_text_is_escaped(self):
        page = cinematic_web.render(self.manifest())
        self.assertIn("&lt;Launch&gt;", page)
        self.assertNotIn("<Launch>", page)

    def test_rejects_external_or_javascript_action(self):
        for href in ("javascript:alert(1)", "//outside.example/path", "/\\\\outside.example"):
            with self.subTest(href=href):
                data = self.manifest()
                data["scenes"][0]["href"] = href
                with self.assertRaises(ValueError):
                    cinematic_web.render(data)

    def test_rejects_non_text_summary_and_action_fields(self):
        data = self.manifest()
        data["summary"] = {"unexpected": "object"}
        with self.assertRaisesRegex(ValueError, "summary"):
            cinematic_web.render(data)
        data = self.manifest()
        data["scenes"][0]["action"] = ["Read"]
        with self.assertRaisesRegex(ValueError, "action"):
            cinematic_web.render(data)

    def test_all_three_examples_generate_distinct_three_scene_pages(self):
        outputs = []
        for path in sorted((ROOT / "examples").glob("*.json")):
            page = cinematic_web.render(json.loads(path.read_text()))
            self.assertEqual(page.count('<section class="scene"'), 3)
            outputs.append(page)
        self.assertEqual(len(outputs), 3)
        self.assertEqual(len(set(outputs)), 3)

    def test_cli_writes_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = Path(tmp) / "story.json"
            output = Path(tmp) / "out" / "index.html"
            manifest.write_text(json.dumps(self.manifest()))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "cinematic_web.py"), str(manifest), str(output)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(output.is_file())
            self.assertIn("One idea", output.read_text())


if __name__ == "__main__":
    unittest.main()
