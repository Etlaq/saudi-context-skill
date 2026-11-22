#!/usr/bin/env python3
"""Export a platform plugin ZIP from the canonical Saudi context skill."""

import argparse
import json
import os
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "skills" / "saudi-context"
PLUGINS = REPO / "plugins"


def relative_path(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        raise ValueError(f"Expected a relative POSIX path, got {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError(f"Path must stay inside the plugin: {value!r}")
    return path


def entries(adapter):
    config = json.loads((adapter / "export.json").read_text(encoding="utf-8"))
    skill_path = relative_path(config["skill_path"])
    files = config["files"]
    if not isinstance(files, list) or not files:
        raise ValueError("An adapter must list its manifest files")
    contents = {PurePosixPath("LICENSE"): REPO / "LICENSE"}
    for name in files:
        path = relative_path(name)
        source = adapter / path
        if not source.resolve().is_relative_to(adapter.resolve()) or not source.is_file():
            raise ValueError(f"Missing or external adapter file: {name}")
        if path in contents or path == skill_path or skill_path in path.parents:
            raise ValueError(f"Archive path conflict: {name}")
        contents[path] = source

    for path, source in skill_files():
        contents[skill_path / path] = source
    return contents


def skill_files():
    # Only release content belongs in a plugin. Editors, Python and local
    # research tools can create extra files beside the canonical sources.
    sources = [SKILL / name for name in (
        "SKILL.md", "NOTICE.md", "scripts/README.md",
        "scripts/saudi_fields.py", "scripts/saudi-fields.mjs",
    )]
    sources.extend(sorted((SKILL / "references").rglob("*.md")))
    sources.extend(sorted((SKILL / "references/assets").glob("*.svg")))
    sources.extend(sorted((SKILL / "evidence").glob("*.md")))
    for source in sources:
        if not source.resolve().is_relative_to(SKILL.resolve()) or not source.is_file():
            raise ValueError(f"Missing or external skill file: {source}")
        yield source.relative_to(SKILL), source


def write_archive(contents, target):
    destination = target.parent
    destination.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=destination, delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        with ZipFile(temporary, "w") as archive:
            for name, source in sorted(contents.items()):
                entry = ZipInfo(str(name))  # fixed timestamp for reproducible builds
                entry.create_system = 3
                entry.external_attr = (0o100755 if source.stat().st_mode & 0o111 else 0o100644) << 16
                archive.writestr(entry, source.read_bytes(), compress_type=ZIP_DEFLATED)
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)
    return target


def main():
    adapters = {p.parent.name: p.parent for p in sorted(PLUGINS.glob("*/export.json"))}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", nargs="?", choices=[*adapters, "skill", "all"])
    parser.add_argument("--list", action="store_true", help="list available platforms")
    parser.add_argument("--output-dir", type=Path, default=REPO / "dist")
    args = parser.parse_args()
    if args.list:
        print("\n".join(adapters))
        return
    if not args.platform:
        parser.error("choose a platform or use --list")
    if args.platform == "skill":
        contents = {PurePosixPath(SKILL.name) / path: source for path, source in skill_files()}
        contents[PurePosixPath(SKILL.name) / "LICENSE"] = REPO / "LICENSE"
        print(write_archive(contents, args.output_dir / f"{SKILL.name}.zip"))
        return
    selected = adapters.values() if args.platform == "all" else [adapters[args.platform]]
    for adapter in selected:
        try:
            print(write_archive(entries(adapter), args.output_dir / f"{SKILL.name}-{adapter.name}.zip"))
        except (KeyError, ValueError, OSError) as exc:
            parser.exit(1, f"{adapter.name}: {exc}\n")


if __name__ == "__main__":
    main()
