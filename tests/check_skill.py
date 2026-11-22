"""Check the shipped guide index, citation pairs and local Markdown file links."""
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "skills" / "saudi-context"
REFERENCES = ROOT / "references"
CITATIONS = REFERENCES / "citations"


def local_links(page):
    for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.path and not url.scheme and not url.netloc:
            yield (page.parent / unquote(url.path)).resolve()


def check():
    errors = []
    index = ROOT / "SKILL.md"
    routes = set(local_links(index))
    guides = {p for p in REFERENCES.rglob("*.md") if not p.is_relative_to(CITATIONS)}
    examples = REFERENCES / "examples"
    for guide in sorted(guides):
        if guide not in routes:
            errors.append(f"Missing route in SKILL.md for {guide.relative_to(ROOT)}")
        if not guide.is_relative_to(examples):
            companion = CITATIONS / guide.relative_to(REFERENCES)
            if companion not in local_links(guide):
                errors.append(f"Missing citation link in {guide.relative_to(ROOT)}")
    for citation in CITATIONS.rglob("*.md"):
        if REFERENCES / citation.relative_to(CITATIONS) not in guides:
            errors.append(f"Orphan citation file {citation.relative_to(ROOT)}")
    pages = subprocess.check_output(
        ["git", "-C", str(REPO), "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "*.md"]
    ).decode().split("\0")
    for name in filter(None, pages):
        page = REPO / name
        if not page.is_file():
            continue
        for target in local_links(page):
            if not target.exists():
                errors.append(f"Broken link in {page.relative_to(REPO)} to {target}")
    return errors


if __name__ == "__main__":
    issues = check()
    if issues:
        raise SystemExit("\n".join(issues))
    print("Skill routes, citation pairs and local file links passed.")
