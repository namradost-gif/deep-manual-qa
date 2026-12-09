"""Structural validator for the Deep Manual QA plugin (stdlib only)."""
import json, pathlib, sys


def _frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    fm = {}
    for line in parts[1].splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def validate(root):
    root = pathlib.Path(root)
    errors, warnings = [], []
    manifest = root / ".claude-plugin" / "plugin.json"
    if not manifest.exists():
        errors.append("missing .claude-plugin/plugin.json")
    else:
        try:
            if "name" not in json.loads(manifest.read_text(encoding="utf-8")):
                errors.append("plugin.json has no 'name'")
        except json.JSONDecodeError as e:
            errors.append(f"plugin.json invalid JSON: {e}")

    items = [(p, p.parent.name) for p in sorted((root / "skills").glob("*/SKILL.md"))]
    items += [(p, None) for p in sorted((root / "agents").glob("*.md"))]
    for path, dirname in items:
        fm = _frontmatter(path)
        label = str(path.relative_to(root))
        if fm is None:
            errors.append(f"{label}: missing frontmatter")
            continue
        for key in ("name", "description"):
            if not fm.get(key):
                errors.append(f"{label}: missing '{key}'")
        if dirname and fm.get("name") and fm["name"] != dirname:
            errors.append(f"{label}: name '{fm['name']}' != directory '{dirname}'")
        if fm.get("description") == "TODO-from-user":
            warnings.append(f"{label}: description is TODO-from-user")
    return errors, warnings


if __name__ == "__main__":
    errs, warns = validate(sys.argv[1] if len(sys.argv) > 1 else ".")
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print(f"{len(errs)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errs else 0)
