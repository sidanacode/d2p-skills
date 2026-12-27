"""Publish the applicable D2P decisions inside each independently installable skill."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "engineering-principles.md"
TOPICS = {
    "discovery": ("Business requirements", "Decision clarity"),
    "design": (
        "Business requirements",
        "Decision clarity",
        "Reuse and ownership",
        "User experience",
        "Technical contracts",
    ),
    "database": ("Business requirements", "Data modeling", "Transactions and queries"),
    "development": (
        "Decision clarity",
        "Reuse and ownership",
        "User experience",
        "Technical contracts",
        "Data modeling",
        "Transactions and queries",
        "Implementation and corrections",
        "Local quality",
    ),
    "verification": ("Decision clarity", "User experience", "Verification"),
    "test-quality": ("Local quality",),
    "release": ("Local quality", "Verification", "Release"),
}


def read_sections() -> dict[str, str]:
    sections = {}
    for section in re.split(r"(?m)^## ", SOURCE.read_text(encoding="utf-8"))[1:]:
        title, _, content = section.partition("\n")
        if title in sections or not content.strip():
            raise ValueError(f"Duplicate or empty principle section: {title}")
        sections[title] = f"## {section.strip()}"
    expected = {"Project decisions"}.union(*TOPICS.values())
    if set(sections) != expected:
        raise ValueError(f"Check topic assignments: {set(sections) ^ expected}")
    return sections


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Report stale copies without writing"
    )
    args = parser.parse_args()
    sections = read_sections()
    stale = []
    for skill, topics in TOPICS.items():
        folder = ROOT / "skills" / f"d2p-{skill}"
        link = "references/engineering-principles.md"
        if f"]({link})" not in (folder / "SKILL.md").read_text(encoding="utf-8"):
            raise ValueError(f"Missing principles link in {skill}")
        path = folder / link
        header = "# Engineering principles\n\nGenerated from the D2P root engineering-principles.md. Edit the source there."
        content = (
            "\n\n".join(
                [header, sections["Project decisions"], *(sections[t] for t in topics)]
            )
            + "\n"
        )
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        if args.check:
            stale.append(skill)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        print("Stale skills:", ", ".join(stale))
        return 1
    print(f"Principles in sync for {len(TOPICS)} skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
