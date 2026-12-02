import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "user_instructions", ROOT / "scripts/install-user-instructions.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class UserInstructionsTests(unittest.TestCase):
    def test_installs_idempotently_and_preserves_conflicts(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            targets = installer.install(home)
            self.assertEqual(installer.install(home), targets)
            self.assertIn("Conventional Commits", targets[0].read_text())
            self.assertIn("applyTo: '**'", targets[1].read_text())
            targets[1].write_text("personal changes")
            targets[0].unlink()
            with self.assertRaises(ValueError):
                installer.install(home)
            self.assertFalse(targets[0].exists())
            self.assertEqual(targets[1].read_text(), "personal changes")
