from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote
import unittest

ROOT = Path(__file__).resolve().parents[1]

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.local_files = []
        self.fragments = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        for key in ('src', 'href'):
            value = attrs.get(key, '')
            if value.startswith('#'):
                self.fragments.append(value[1:])
            elif value and not value.startswith(('http:', 'https:', 'mailto:', 'tel:', 'data:')):
                self.local_files.append(unquote(value.split('#', 1)[0]))

class SiteSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = SiteParser()
        cls.parser.feed((ROOT / 'index.html').read_text(encoding='utf-8'))

    def test_local_assets_and_stylesheet_exist(self):
        self.assertGreater(len(self.parser.local_files), 0)
        for relative in self.parser.local_files:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), f'Missing local reference: {relative}')

    def test_navigation_fragments_resolve(self):
        self.assertGreater(len(self.parser.fragments), 0)
        self.assertTrue(set(self.parser.fragments).issubset(self.parser.ids))

    def test_service_sections_are_present(self):
        for section in ('estudio', 'servicos', 'trabalhos', 'contato'):
            with self.subTest(section=section):
                self.assertIn(section, self.parser.ids)

if __name__ == '__main__':
    unittest.main()
