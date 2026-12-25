import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTest(unittest.TestCase):
    def test_pi_package(self):
        package = json.loads((ROOT / "package.json").read_text())
        self.assertIn("pi-package", package["keywords"])
        self.assertEqual(package["pi"], {"skills": ["./skills"]})
        self.assertIn("skills", package["files"])
        self.assertTrue((ROOT / package["pi"]["skills"][0]).is_dir())
        self.assertNotIn("scripts", package)
