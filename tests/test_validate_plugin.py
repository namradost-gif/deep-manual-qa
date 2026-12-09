import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from validate_plugin import validate  # noqa: E402


def make(root, skill_name="demo", desc="Real description", dirname="demo", body="body\n"):
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text('{"name": "p", "version": "1.0.0"}')
    d = root / "skills" / dirname
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(f"---\nname: {skill_name}\ndescription: {desc}\n---\n{body}")
    return d


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.r = pathlib.Path(self.t.name)

    def tearDown(self):
        self.t.cleanup()

    def test_missing_manifest_is_error(self):
        errors, _ = validate(self.r)
        self.assertTrue(any("plugin.json" in e for e in errors))

    def test_valid_skill_passes(self):
        make(self.r)
        self.assertEqual(validate(self.r), ([], []))

    def test_name_dir_mismatch_is_error(self):
        make(self.r, skill_name="other")
        errors, _ = validate(self.r)
        self.assertTrue(any("other" in e for e in errors))

    def test_missing_name_is_error(self):
        make(self.r)
        (self.r / "skills" / "demo" / "SKILL.md").write_text("---\ndescription: x\n---\nbody")
        errors, _ = validate(self.r)
        self.assertTrue(any("'name'" in e for e in errors))

    def test_unquoted_colon_in_description_is_error(self):
        make(self.r, desc="Usability evaluation: navigation and forms")
        errors, _ = validate(self.r)
        self.assertTrue(any("invalid YAML" in e and "description" in e for e in errors))

    def test_quoted_description_with_colon_passes(self):
        make(self.r, desc='"Usability evaluation: navigation and \\"forms\\""')
        self.assertEqual(validate(self.r), ([], []))

    def test_agent_missing_frontmatter_is_error(self):
        make(self.r)
        (self.r / "agents").mkdir()
        (self.r / "agents" / "a.md").write_text("no frontmatter")
        errors, _ = validate(self.r)
        self.assertTrue(any("a.md" in e for e in errors))

    def test_invalid_plugin_json_is_error(self):
        make(self.r)
        (self.r / ".claude-plugin" / "plugin.json").write_text("{not json")
        errors, _ = validate(self.r)
        self.assertTrue(any("invalid JSON" in e for e in errors))

    def test_invalid_marketplace_is_error(self):
        make(self.r)
        (self.r / ".claude-plugin" / "marketplace.json").write_text('{"name": "m", "plugins": []}')
        errors, _ = validate(self.r)
        self.assertTrue(any("marketplace.json" in e for e in errors))

    def test_broken_reference_is_error(self):
        make(self.r, body="See `references/missing.md`\n")
        errors, _ = validate(self.r)
        self.assertTrue(any("missing.md" in e for e in errors))

    def test_valid_reference_passes(self):
        d = make(self.r, body="See `references/there.md`\n")
        (d / "references").mkdir()
        (d / "references" / "there.md").write_text("x")
        self.assertEqual(validate(self.r)[0], [])

    def test_real_repository_is_valid(self):
        errors, warnings = validate(ROOT)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])


if __name__ == "__main__":
    unittest.main()
