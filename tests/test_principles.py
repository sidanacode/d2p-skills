import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PrinciplesTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pack = Path(tmp.name)
        self.source = self.pack / "engineering-principles.md"
        shutil.copyfile(ROOT / self.source.name, self.source)
        shutil.copytree(ROOT / "skills", self.pack / "skills")
        self.script = self.pack / "scripts" / "sync_principles.py"
        self.script.parent.mkdir()
        shutil.copyfile(ROOT / "scripts" / self.script.name, self.script)

    def sync(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.script), *args],
            check=False,
            cwd=self.pack,
            capture_output=True,
            text=True,
        )

    def test_selected_sections_update_and_check_is_read_only(self) -> None:
        initial = self.sync("--check")
        self.assertEqual(initial.returncode, 0, initial.stderr or initial.stdout)
        marker = "Sample update for the release section"
        content = self.source.read_text(encoding="utf-8")
        self.source.write_text(
            content.replace("## Release\n", f"## Release\n\n{marker}\n"),
            encoding="utf-8",
        )
        copies = list(self.pack.glob("skills/*/references/engineering-principles.md"))
        before = {path: path.read_bytes() for path in copies}
        stale = self.sync("--check")
        self.assertEqual(stale.returncode, 1)
        self.assertIn("release", stale.stdout)
        self.assertEqual(before, {path: path.read_bytes() for path in copies})
        self.assertEqual(self.sync().returncode, 0)
        changed = [p.parent.parent.name for p in copies if p.read_bytes() != before[p]]
        self.assertEqual(changed, ["d2p-release"])
        self.assertEqual(self.sync("--check").returncode, 0)

    def test_isolated_skills_have_local_references(self) -> None:
        skills = list(self.pack.glob("skills/*/SKILL.md"))
        self.assertTrue(skills)
        for skill in skills:
            with self.subTest(skill=skill.parent.name):
                target = self.pack / "isolated" / skill.parent.name
                shutil.copytree(skill.parent, target)
                local = target / "references" / self.source.name
                self.assertIn(
                    f"](references/{self.source.name})",
                    (target / skill.name).read_text(encoding="utf-8"),
                )
                self.assertGreater(local.stat().st_size, 0)

    def test_decision_clarity_reaches_only_the_four_ui_workflows(self) -> None:
        content = self.source.read_text(encoding="utf-8")
        heading = "## Decision clarity\n"
        marker = "Sample decision about the next action"
        self.source.write_text(
            content.replace(heading, heading + marker + "\n"), encoding="utf-8"
        )
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        recipients = {
            path.parent.parent.name
            for path in self.pack.glob("skills/*/references/engineering-principles.md")
            if marker in path.read_text(encoding="utf-8")
        }
        self.assertEqual(
            recipients,
            {"d2p-discovery", "d2p-design", "d2p-development", "d2p-verification"},
        )


if __name__ == "__main__":
    unittest.main()
