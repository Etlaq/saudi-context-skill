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
    def test_standalone_upload(self):
        with TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, str(EXPORT), "skill", "--output-dir", tmp],
                           check=True, capture_output=True)
            with ZipFile(Path(tmp) / "saudi-context.zip") as archive:
                self.assertIsNone(archive.testzip())
                expected = {f"saudi-context/{p.relative_to(SOURCE).as_posix()}"
                            for p in SOURCE.rglob("*") if p.is_file()
                            and "__pycache__" not in p.parts and not p.name.startswith(".")}
                self.assertEqual(set(archive.namelist()), expected | {"saudi-context/LICENSE"})
                self.assertEqual(archive.read("saudi-context/SKILL.md"), (SOURCE / "SKILL.md").read_bytes())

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
                    skill = extracted / "library"
                    pages = sorted((extracted / config["skills_path"]).glob("*/SKILL.md"))
                    expected = {"saudi-arabic-writing", "saudi-culture", "saudi-commerce",
                                "saudi-digital-products", "saudi-regulation"}
                    self.assertEqual({page.parent.name for page in pages}, expected)
                    routes = set()
                    for page in pages:
                        self.assertIn(f"\nname: {page.parent.name}\n", page.read_text())
                        routes.update(local_links(page))
                    guides = {p for p in (skill / "references").rglob("*.md")
                              if "citations" not in p.parts}
                    self.assertTrue(guides <= routes, guides - routes)
                    self.assertTrue(all(p.is_relative_to(skill) and p.is_file() for p in routes))
                    source_files = {p.relative_to(SOURCE) for p in SOURCE.rglob("*")
                                    if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")}
                    source_files.remove(Path("SKILL.md"))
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
