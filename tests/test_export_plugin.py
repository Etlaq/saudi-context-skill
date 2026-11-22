"""Exercise platform exports through the documented command line."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from check_skill import local_links

REPO = Path(__file__).resolve().parents[1]
SOURCE = REPO / "skills/saudi-context"
EXPORT = REPO / "scripts/export_plugin.py"


class ExportTest(unittest.TestCase):
    def test_platforms(self):
        with TemporaryDirectory() as tmp:
            work = Path(tmp)
            args = [sys.executable, str(EXPORT), "all", "--output-dir", "packages"]
            subprocess.run(args, cwd=work, check=True, capture_output=True)
            packages = sorted((work / "packages").glob("*.zip"))
            platforms = {p.parent.name for p in (REPO / "plugins").glob("*/export.json")}
            self.assertEqual({p.stem.removeprefix("saudi-context-") for p in packages}, platforms)
            first = {p: p.read_bytes() for p in packages}
            subprocess.run(args, cwd=work, check=True, capture_output=True)
            for package in packages:
                platform = package.stem.removeprefix("saudi-context-")
                with self.subTest(platform=platform):
                    self.assertEqual(first[package], package.read_bytes())
                    adapter = REPO / "plugins" / platform
                    config = json.loads((adapter / "export.json").read_text())
                    extracted = work / platform
                    with ZipFile(package) as archive:
                        self.assertIsNone(archive.testzip())
                        archive.extractall(extracted)
                    for path in config["files"]:
                        self.assertEqual((extracted / path).read_bytes(), (adapter / path).read_bytes())
                    skill = extracted / config["skill_path"]
                    source_files = {p.relative_to(SOURCE) for p in SOURCE.rglob("*")
                                    if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")}
                    self.assertEqual({p.relative_to(skill) for p in skill.rglob("*") if p.is_file()}, source_files)
                    for path in source_files:
                        self.assertEqual((skill / path).read_bytes(), (SOURCE / path).read_bytes())
                    for page in skill.rglob("*.md"):
                        for link in local_links(page):
                            self.assertTrue(link.is_relative_to(skill) and link.exists(), (page, link))
                    for command in ([sys.executable, "-I", "-B", "scripts/saudi_fields.py"],
                                    ["node", "scripts/saudi-fields.mjs"]):
                        result = subprocess.check_output([*command, "iban", "SA0380000000608010167519"], cwd=skill)
                        self.assertTrue(json.loads(result)["ok"])


if __name__ == "__main__":
    unittest.main()
