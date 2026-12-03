"""Check the standalone skill and optionally build and verify an inert ZIP."""
import re
import stat
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "design-reference"
PACKAGE = (
    "LICENSE",
    "SKILL.md",
    "references/delivery.md",
    "references/evidence.md",
    "references/images.md",
    "references/retrieval.md",
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_skill():
    entries = list(SKILL.rglob("*"))
    require(all(not path.is_symlink() for path in entries), "Unexpected symlink")
    actual = {path.relative_to(SKILL).as_posix() for path in entries if path.is_file()}
    require(actual == set(PACKAGE), f"Unexpected file list: {actual}")
    files = {name: (SKILL / name).read_bytes() for name in PACKAGE}
    documents = {name: data.decode("utf-8") for name, data in files.items()}
    _, header, body = documents["SKILL.md"].split("---\n", 2)
    require(f"name: {SKILL.name}" in header.splitlines(), "Skill name differs from folder")
    description = re.search(r"^description: (.+)$", header, re.MULTILINE)
    require(description and 0 < len(description[1]) <= 1024, "Invalid description")
    require((SKILL / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), "License mismatch")
    for name, document in documents.items():
        for target in re.findall(r"\]\(([^)]+)\)", document):
            if target.startswith("https://"):
                continue
            resolved = (SKILL / name).parent / target
            require(SKILL in resolved.resolve().parents, f"External relative link: {target}")
            require(resolved.is_file(), f"Broken link: {name} -> {target}")
    for name in PACKAGE:
        if name.startswith("references/"):
            require(f"]({name})" in body, f"Reference not discoverable: {name}")
    print(f"Static checks passed for {len(files)} allowlisted files")
    return {f"{SKILL.name}/{name}": data for name, data in files.items()}


def write_and_verify(destination, files):
    with ZipFile(destination, "x", compression=ZIP_DEFLATED) as archive:
        for name, data in files.items():
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(destination) as archive:
        require(archive.namelist() == list(files), "Archive layout mismatch")
        require(archive.testzip() is None, "ZIP CRC failure")
        for name, data in files.items():
            require(archive.read(name) == data, f"Archive content mismatch: {name}")
    print(f"Archive verified: {destination.stat().st_size} compressed bytes, "
          f"{sum(map(len, files.values()))} unpacked bytes")


if __name__ == "__main__":
    require(len(sys.argv) <= 2, "Usage: check.py [new-archive.zip]")
    package = check_skill()
    if len(sys.argv) == 2:
        write_and_verify(Path(sys.argv[1]), package)
