"""Canonical root sample catalog, shared by preview tools and validation."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("en", "es", "pt")
FAMILIES = ("core", "c4", "connectors")
THEMES = ("light", "dark")


def catalog():
    items = json.loads((ROOT / "samples/index.json").read_text(encoding="utf-8"))
    slugs, paths = set(), set()
    for item in items:
        assert item["family"] in FAMILIES, item
        assert item["theme"] in THEMES, item
        scenario = item["scenario"]
        assert scenario and all(c in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in scenario), item
        assert item["path"] == f'base/{item["family"]}/{scenario}/{item["theme"]}/architecture.drawio', item
        assert item["slug"] not in slugs and item["path"] not in paths, item
        slugs.add(item["slug"])
        paths.add(item["path"])
    return items


def sample_paths(language=None, sample=None, family=None, theme=None):
    """Select a scenario or legacy slug; theme can narrow a scenario selection."""
    return sorted(ROOT / "samples" / lang / item["path"]
                  for lang in LANGUAGES if language is None or lang == language
                  for item in catalog()
                  if (sample is None or sample in (item["slug"], item["scenario"]))
                  and (family is None or item["family"] == family)
                  and (theme is None or item["theme"] == theme))
