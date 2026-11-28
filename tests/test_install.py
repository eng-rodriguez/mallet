import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("install", ROOT / "scripts/install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallerTests(unittest.TestCase):
    def test_installs_identical_skills_for_both_clients(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installer.install(root)
            for skill in (ROOT / "core/skills").iterdir():
                expected = (skill / "SKILL.md").read_text()
                for provider in (".github", ".claude"):
                    self.assertEqual(expected, (root / provider / "skills" / skill.name / "SKILL.md").read_text())
            self.assertEqual((root / "AGENTS.md").read_text(), (root / "CLAUDE.md").read_text())

    def test_conflicts_leave_existing_files_untouched(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            existing = root / "CLAUDE.md"
            existing.write_text("existing")
            with self.assertRaises(ValueError):
                installer.install(root)
            self.assertEqual(existing.read_text(), "existing")
            self.assertFalse((root / "AGENTS.md").exists())

    def test_preview_writes_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertGreater(installer.install(root, check=True), 0)
            self.assertEqual(list(root.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
