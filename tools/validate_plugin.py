"""Structural validator for the Deep Manual QA plugin (stdlib only).

Checks manifests, skill/agent frontmatter and that relative file references
written in backticks (e.g. `references/x.md`, `../other-skill/templates/y.md`)
point to files that exist. Returns (errors, warnings).
"""
import json
import pathlib
import re
import sys

REF = re.compile(r"`([^`\s<>*]+/[^`\s<>*]*\.(?:md|py|json))`")


def _frontmatter(path):
    text = path.read_text(encoding="utf-8-sig")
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


def _json(path, errors, label):
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        errors.append(f"{label}: invalid JSON: {e}")
        return None
    return data


def _check_manifests(root, errors, warnings):
    manifest = root / ".claude-plugin" / "plugin.json"
    if not manifest.exists():
        errors.append("missing .claude-plugin/plugin.json")
    else:
        data = _json(manifest, errors, "plugin.json")
        if data is not None:
            if not data.get("name"):
                errors.append("plugin.json has no 'name'")
            if not data.get("version"):
                warnings.append("plugin.json has no 'version' (raise it on every release so users get updates)")
    market = root / ".claude-plugin" / "marketplace.json"
    if market.exists():
        data = _json(market, errors, "marketplace.json")
        if data is not None:
            if not data.get("name"):
                errors.append("marketplace.json has no 'name'")
            plugins = data.get("plugins")
            if not isinstance(plugins, list) or not plugins:
                errors.append("marketplace.json needs a non-empty 'plugins' list")
            else:
                for i, pl in enumerate(plugins):
                    for key in ("name", "source"):
                        if not pl.get(key):
                            errors.append(f"marketplace.json plugins[{i}] has no '{key}'")


def _check_refs(root, path, base, errors):
    text = path.read_text(encoding="utf-8-sig")
    for m in REF.finditer(text):
        ref = m.group(1)
        if ref.startswith(("http", "/")):
            continue
        if not (base / ref).resolve().exists():
            errors.append(f"{path.relative_to(root)}: broken reference `{ref}` (relative to {base.relative_to(root) if base != root else '.'})")


def validate(root):
    root = pathlib.Path(root)
    errors, warnings = [], []
    _check_manifests(root, errors, warnings)

    skills = sorted((root / "skills").glob("*/SKILL.md"))
    agents = sorted((root / "agents").glob("*.md"))
    for path, dirname in [(p, p.parent.name) for p in skills] + [(p, None) for p in agents]:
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

    for skill in sorted(p for p in (root / "skills").glob("*") if p.is_dir()):
        for md in sorted(skill.rglob("*.md")):
            _check_refs(root, md, skill, errors)
    for md in agents + [root / "README.md"]:
        if md.exists():
            _check_refs(root, md, root, errors)
    return errors, warnings


if __name__ == "__main__":
    errs, warns = validate(sys.argv[1] if len(sys.argv) > 1 else ".")
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    print(f"{len(errs)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errs else 0)
