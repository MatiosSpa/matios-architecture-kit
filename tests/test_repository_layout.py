"""Edition separation must preserve navigable documentation and distribution licensing."""
from pathlib import Path
import os
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositoryLayoutTests(unittest.TestCase):
    def test_standalone_distribution_license_matches_repository(self):
        self.assertEqual((ROOT / 'LICENSE').read_bytes(), (ROOT / 'drawio/LICENSE').read_bytes())
        self.assertEqual((ROOT / 'LICENSE').read_text(), (ROOT / 'mermaid/LICENSE').read_text())

    def test_documentation_and_gallery_local_links_resolve(self):
        paths = []
        for directory, folders, files in os.walk(ROOT):
            folders[:] = [name for name in folders if name not in
                          {'.git', 'node_modules', '.venv', '__pycache__', '.render-staging'}]
            paths.extend(Path(directory) / name for name in files if Path(name).suffix in {'.md', '.html'})
        for path in paths:
            if '.git' in path.parts:
                continue
            for pair in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"', path.read_text(encoding='utf-8')):
                target = next(value for value in pair if value).split('#')[0]
                if not target or re.match(r'^[a-zA-Z][\w+.-]*:', target):
                    continue
                with self.subTest(document=path.relative_to(ROOT), link=target):
                    self.assertTrue((path.parent / target).exists())


if __name__ == '__main__':
    unittest.main()
