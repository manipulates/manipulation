"""Assemble the website source in .site/ from the Markdown in this repo.

The repo stays the only place to edit. Run this, then
`zensical build -f .site/mkdocs.yml`.
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".site"
CONTENT = OUT / "content"

CATEGORIES = {
    "reality-distortion": "Reality distortion",
    "emotional-pressure": "Emotional pressure",
    "attachment-and-affection": "Attachment and affection",
    "self-worth": "Self-worth and rapport",
    "influence-and-compliance": "Influence and compliance",
}

# File names that differ between GitHub and the website.
LINKS = {
    "](../README.md": "](../index.md",
    "](README.md": "](index.md",
    "](HELP.md": "](help.md",
    "](LICENSE)": "](license.md)",
    "](../attacks/)": "](../index.md#social-engineering-attacks)",
}


def publish(source, target):
    text = source.read_text(encoding="utf-8")
    # The pointer to the website only makes sense on GitHub.
    text = re.sub(r"^You can also \[read the guide as a website\].*\n\n", "", text, flags=re.M)
    for old, new in LINKS.items():
        text = text.replace(old, new)
    path = CONTENT / target
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def field(path, name):
    match = re.search(rf'^{name}: "?(.*?)"?$', path.read_text(encoding="utf-8"), re.M)
    if not match:
        raise SystemExit(f"{path} is missing '{name}' in its front matter")
    return match.group(1)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    CONTENT.mkdir(parents=True)

    publish(ROOT / "README.md", "index.md")
    publish(ROOT / "HELP.md", "help.md")
    publish(ROOT / "CONTRIBUTING.md", "CONTRIBUTING.md")
    publish(ROOT / "docs" / "social-engineering.md", "docs/social-engineering.md")
    legal = (ROOT / "LICENSE").read_text(encoding="utf-8")
    (CONTENT / "license.md").write_text(f"# License\n\n```text\n{legal}\n```\n", encoding="utf-8")

    tactics = sorted((ROOT / "tactics").glob("*.md"), key=lambda p: int(field(p, "number")))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    order = re.findall(r"\]\(attacks/([\w-]+)\.md\)", readme)
    attacks = sorted(
        (ROOT / "attacks").glob("*.md"),
        key=lambda p: order.index(p.stem) if p.stem in order else len(order),
    )
    for page in tactics:
        publish(page, f"tactics/{page.name}")
    for page in attacks:
        publish(page, f"attacks/{page.name}")

    by_category = [
        {label: [{field(p, "title"): f"tactics/{p.name}"} for p in tactics if field(p, "category") == key]}
        for key, label in CATEGORIES.items()
    ]
    config = {
        "site_name": "Manipulation Field Guide",
        "site_description": "Manipulation tactics and social engineering attacks, with warning signs, defenses, and where to get help.",
        "site_url": "https://manipulates.github.io/manipulation-field-guide/",
        "repo_url": "https://github.com/manipulates/manipulation-field-guide",
        "repo_name": "GitHub",
        "copyright": "By manipulates, licensed under CC BY-NC-SA 4.0",
        "docs_dir": "content",
        "site_dir": "public",
        "nav": [
            {"Home": "index.md"},
            {"Get help": "help.md"},
            {"Tactics": by_category},
            {"Attacks": [{field(p, "title"): f"attacks/{p.name}"} for p in attacks]},
            {"Security overview": "docs/social-engineering.md"},
            {"About": [{"Contributing": "CONTRIBUTING.md"}, {"License": "license.md"}]},
        ],
        "theme": {
            "name": "material",
            # No web fonts, so reading the site does not call out to a font host.
            "font": False,
            "features": ["navigation.tabs", "navigation.top", "navigation.footer", "search.highlight"],
            "palette": [
                {"media": "(prefers-color-scheme: light)", "scheme": "default",
                 "toggle": {"icon": "material/weather-night", "name": "Use dark mode"}},
                {"media": "(prefers-color-scheme: dark)", "scheme": "slate",
                 "toggle": {"icon": "material/weather-sunny", "name": "Use light mode"}},
            ],
        },
    }
    # JSON is valid YAML, which avoids needing a YAML library here.
    (OUT / "mkdocs.yml").write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"{len(tactics)} tactics and {len(attacks)} attacks ready in {OUT}")


if __name__ == "__main__":
    main()
