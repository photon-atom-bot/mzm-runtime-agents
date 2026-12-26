from pathlib import Path
import re
import unittest
ROOT = Path(__file__).resolve().parents[1] / "upstream/mzm-windows-sdk/runtime/agents"
class ScaffoldInventoryTests(unittest.TestCase):
    def test_expected_contiguous_artifact_range(self):
        files = sorted(ROOT.glob("artifact-*.cs"))
        self.assertEqual(len(files), 30)
        self.assertEqual([int(p.stem.split("-")[1]) for p in files], list(range(151, 181)))
    def test_metadata_matches_each_path(self):
        for number in range(151, 181):
            text = (ROOT / f"artifact-{number}.cs").read_text(encoding="utf-8")
            self.assertIn(f"namespace Mzm.WindowsSdk.Artifact{number};", text)
            self.assertIn(f"class Artifact{number}Info", text)
            self.assertIn('Section = "Agent Runtime"', text)
            self.assertIn(f"ArtifactNumber = {number};", text)
            self.assertIn("not a production implementation", text)
if __name__ == "__main__": unittest.main()
