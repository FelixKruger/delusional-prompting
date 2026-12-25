"""Check portable release structure, not model performance."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
required = {
    "SKILL.md", "README.md", "LICENSE", "VALIDATION.md",
    "agents/openai.yaml", "references/domain-playbook.md",
    "references/research.md", "references/review-checklist.md",
    "references/worked-example.md", "assets/island.jpg",
    "assets/product.jpg", "tests/check_release.py",
    "assets/beaververse-before.jpg", "assets/nearly-town.jpg",
    "assets/nearly-flume.jpg", "references/beaververse-comparison.md",
    "assets/nearly-nest.jpg", "assets/nearly-giant.jpg",
}
errors = []
for item in sorted(required):
    if not (root / item).is_file():
        errors.append("Missing: " + item)
skill = (root / "SKILL.md").read_text(encoding="utf-8")
head = skill.split("---", 2)
if len(head) != 3 or head[0].strip():
    errors.append("Missing frontmatter")
elif not re.search(r"^name: delusional-prompting$", head[1], re.M):
    errors.append("Incorrect name")
if not re.search(r"^description: .+", head[1], re.M):
    errors.append("Missing description")
if "license: MIT" not in head[1] or 'version: "1.1.0"' not in head[1]:
    errors.append("Incorrect release metadata")
for path in sorted(root.rglob("*.md")):
    if ".git" in path.parts:
        continue
    text = path.read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith(("https://", "http://", "#")):
            continue
        target = (path.parent / link.split("#", 1)[0]).resolve()
        if not target.is_file() and not target.is_dir():
            errors.append(f"{path.name}: broken link {link}")
    if re.search(r"[A-Za-z]:[\\/](?:Users|Documents)[\\/]", text):
        errors.append(f"{path.name}: machine-specific absolute path")
for asset in ("island.jpg", "product.jpg", "beaververse-before.jpg", "nearly-town.jpg", "nearly-flume.jpg", "nearly-nest.jpg", "nearly-giant.jpg"):
    path = root / "assets" / asset
    if path.exists() and not path.read_bytes().startswith(b"\xff\xd8"):
        errors.append("Invalid JPEG: " + asset)
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"PASS: {len(required)} required files, metadata, relative links, JPEG signatures, absolute-path check.")
