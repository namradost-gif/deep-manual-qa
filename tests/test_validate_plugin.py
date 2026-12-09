import sys, tempfile, unittest, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from validate_plugin import validate

def make(root, skill_name="demo", desc="Real description", dirname="demo"):
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text('{"name": "p"}')
    d = root / "skills" / dirname
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(f"---\nname: {skill_name}\ndescription: {desc}\n---\nbody\n")

class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.r = pathlib.Path(self.t.name)
    def tearDown(self): self.t.cleanup()
    def test_missing_manifest_is_error(self):
        errors, _ = validate(self.r)
        self.assertTrue(any("plugin.json" in e for e in errors))
    def test_valid_skill_passes(self):
        make(self.r); errors, warns = validate(self.r)
        self.assertEqual((errors, warns), ([], []))
    def test_todo_description_is_warning(self):
        make(self.r, desc="TODO-from-user"); errors, warns = validate(self.r)
        self.assertEqual(errors, []); self.assertEqual(len(warns), 1)
    def test_name_dir_mismatch_is_error(self):
        make(self.r, skill_name="other"); errors, _ = validate(self.r)
        self.assertTrue(any("other" in e for e in errors))
    def test_agent_missing_frontmatter_is_error(self):
        make(self.r); (self.r / "agents").mkdir()
        (self.r / "agents" / "a.md").write_text("no frontmatter")
        errors, _ = validate(self.r)
        self.assertTrue(any("a.md" in e for e in errors))

if __name__ == "__main__": unittest.main()
