import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_skill_metadata_is_discoverable(self):
        for path in (ROOT / "core/skills").glob("*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                text = path.read_text()
                self.assertTrue(text.startswith("---\n"))
                frontmatter = text.split("---", 2)[1]
                fields = dict(
                    line.split(":", 1)
                    for line in frontmatter.strip().splitlines()
                    if ":" in line
                )
                self.assertEqual(fields["name"].strip(), path.parent.name)
                self.assertRegex(fields["name"].strip(), r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertTrue(fields["description"].strip())

    def test_five_visible_commands_and_unique_metadata(self):
        visible = set()
        for path in (ROOT / "core/skills").glob("*/SKILL.md"):
            frontmatter = path.read_text().split("---", 2)[1]
            fields = [line.split(":", 1)[0] for line in frontmatter.strip().splitlines() if ":" in line]
            self.assertEqual(len(fields), len(set(fields)), path)
            if "user-invocable: false" not in frontmatter:
                visible.add(path.parent.name)
        self.assertEqual(visible, {"delivery", "small-change", "review", "ticket", "investigate"})

    def test_json_and_scenarios_parse(self):
        json.loads((ROOT / "evals/scenarios.json").read_text())
        scenarios = json.loads((ROOT / "evals/scenarios.json").read_text())
        ids = [scenario["id"] for scenario in scenarios]
        self.assertEqual(len(ids), len(set(ids)))
        for scenario in scenarios:
            self.assertIn("request", scenario)
            self.assertIn("checks", scenario)
            self.assertIn("review", scenario)

    def test_internal_markdown_links_resolve(self):
        for path in (ROOT / "docs").rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" in target or target.startswith("#"):
                    continue
                target = target.split("#")[0]
                with self.subTest(path=path, target=target):
                    self.assertTrue((path.parent / target).exists(), (path, target))

    def test_reference_and_license_provenance_are_present(self):
        self.assertTrue((ROOT / "reference").is_dir())
        text = (ROOT / "LICENSE.md").read_text()
        self.assertIn("Copyright (c) 2026 Josue Rodriguez", text)


if __name__ == "__main__":
    unittest.main()
