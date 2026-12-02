import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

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

    def test_update_preserves_locally_modified_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installer.install(root)
            target = root / "AGENTS.md"
            target.write_text("local edit")
            with self.assertRaises(ValueError):
                installer.install(root, update=True)
            self.assertEqual(target.read_text(), "local edit")

    def test_update_manifest_tracks_provider_targets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installer.install(root, provider="copilot")
            manifest = root / ".mallet/install.json"
            data = json.loads(manifest.read_text())
            self.assertEqual(data["provider"], "copilot")
            self.assertIn("AGENTS.md", data["targets"])
            self.assertTrue(all(".claude/" not in path for path in data["targets"]))

    def test_codex_can_extend_legacy_copilot_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installer.install(root, provider="copilot")
            installer.install(root, update=True, provider="codex")
            for source in (ROOT / "core/skills").glob("*/SKILL.md"):
                for parent in (".agents", ".github"):
                    self.assertEqual((root / parent / "skills" / source.parent.name / source.name).read_bytes(),
                                     source.read_bytes())
            data = json.loads((root / installer.MANIFEST).read_text())
            self.assertIn(".github/skills/ticket/SKILL.md", data["targets"])
            self.assertFalse((root / "CLAUDE.md").exists())

    def test_skill_references_are_installed_and_conflicts_are_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installer.install(root, provider="codex")
            reference = root / ".agents/skills/platform/references/terraform.md"
            self.assertEqual(reference.read_bytes(),
                             (ROOT / "core/skills/platform/references/terraform.md").read_bytes())
            reference.write_text("local reference")
            with self.assertRaisesRegex(ValueError, "terraform.md"):
                installer.install(root, update=True, provider="codex")
            self.assertEqual(reference.read_text(), "local reference")

    def test_update_refuses_unmanaged_and_deleted_targets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            installer.install(root, provider="copilot")
            unmanaged = root / "CLAUDE.md"
            unmanaged.write_text("project instructions")
            with self.assertRaisesRegex(ValueError, "CLAUDE.md"):
                installer.install(root, update=True)
            self.assertEqual(unmanaged.read_text(), "project instructions")
            (root / "AGENTS.md").unlink()
            with self.assertRaisesRegex(ValueError, "AGENTS.md"):
                installer.install(root, update=True, provider="copilot")
            self.assertFalse((root / "AGENTS.md").exists())

    def test_symlinked_parent_cannot_redirect_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            outside = Path(directory) / "outside"
            outside.mkdir()
            (root / ".agents").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "Invalid installation path"):
                installer.install(root, provider="codex")
            self.assertEqual(list(outside.iterdir()), [])
            self.assertFalse((root / "AGENTS.md").exists())

    def test_failed_install_can_be_retried(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            write_snapshot = installer.write_snapshot

            def fail_manifest(target, content):
                if target == root / installer.MANIFEST:
                    raise OSError("simulated manifest write failure")
                write_snapshot(target, content)

            with patch.object(installer, "write_snapshot", side_effect=fail_manifest):
                with self.assertRaisesRegex(OSError, "simulated manifest write failure"):
                    installer.install(root, provider="codex")
            self.assertFalse((root / "AGENTS.md").exists())
            self.assertEqual(list(root.rglob("SKILL.md")), [])
            installer.install(root, provider="codex")
            self.assertTrue((root / installer.MANIFEST).is_file())


if __name__ == "__main__":
    unittest.main()
