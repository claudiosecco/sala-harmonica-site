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
        self.images = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        if tag == 'img':
            self.images += 1
        for key in ('src', 'href'):
            value = attrs.get(key, '')
            if value.startswith('#'):
                self.fragments.append(value[1:])
            elif value and not value.startswith(('http:', 'https:', 'mailto:', 'tel:', 'data:')):
                self.local_files.append(unquote(value.split('#', 1)[0]))

class SiteSmokeTests(unittest.TestCase):
    def test_all_pages_resolve_local_files_and_fragments(self):
        pages = [ROOT / name for name in ('index.html', 'galeria.html', 'producoes.html')]
        for page in pages:
            parser = SiteParser()
            parser.feed(page.read_text(encoding='utf-8'))
            for relative in parser.local_files:
                with self.subTest(page=page.name, path=relative):
                    self.assertTrue((ROOT / relative).is_file(), f'Missing local reference: {relative}')
            self.assertTrue(set(parser.fragments).issubset(parser.ids), page.name)

    def test_gallery_includes_all_nine_photographs(self):
        parser = SiteParser()
        parser.feed((ROOT / 'galeria.html').read_text(encoding='utf-8'))
        self.assertEqual(parser.images, 11)  # 9 photographs plus header and footer brand marks.
        for name in ('77E0AE24-FB8D-4A69-97E4-6F23A60FBE7F.JPEG', 'IMG_0282.jpg', 'IMG_0283.jpg', 'IMG_0284.jpg', 'IMG_0286.jpg', 'IMG_0287.jpg', 'IMG_0288.jpg', 'IMG_0289.jpg', 'IMG_0291.jpg'):
            self.assertIn(name, (ROOT / 'galeria.html').read_text(encoding='utf-8'))

    def test_productions_and_contact_methods_are_linked(self):
        productions = (ROOT / 'producoes.html').read_text(encoding='utf-8')
        home = (ROOT / 'index.html').read_text(encoding='utf-8')
        gallery = (ROOT / 'galeria.html').read_text(encoding='utf-8')
        self.assertIn('https://www.youtube.com/watch?v=bwGd4E0EJrs', productions)
        self.assertEqual(productions.count('<iframe'), 7)
        self.assertIn('w.soundcloud.com/player/', productions)
        self.assertIn('api.soundcloud.com%2Ftracks%2F2459328708', productions)
        self.assertIn('loading="lazy"', productions)
        self.assertIn('href="https://soundcloud.com/claudiosecco/paper-wings"', productions)
        self.assertIn('<h2>Paper Wings</h2>', productions)
        self.assertIn('Composição e produção musical:', productions)
        styles = (ROOT / 'styles.css').read_text(encoding='utf-8')
        self.assertIn('grid-template-columns: minmax(0, 1fr)', styles)
        self.assertIn('.production-copy {\n    padding: 24px 20px;', styles)
        self.assertIn('min-width: 0;', styles)
        self.assertIn('overflow: hidden;', styles)
        self.assertIn('youtube-nocookie.com/embed/bwGd4E0EJrs', productions)
        self.assertIn('referrerpolicy="strict-origin-when-cross-origin"', productions)
        self.assertIn('href="https://www.youtube.com/watch?v=bwGd4E0EJrs"', productions)
        self.assertIn('class="instagram-media"', productions)
        self.assertIn('data-instgrm-permalink="https://www.instagram.com/reel/DdSGUNQBOwA/', productions)
        self.assertIn('href="https://www.instagram.com/reel/DdSGUNQBOwA/"', productions)
        script = (ROOT / 'script.js').read_text(encoding='utf-8')
        self.assertIn('https://www.instagram.com/embed.js', script)
        self.assertIn('new IntersectionObserver', script)
        self.assertIn('youtube-nocookie.com/embed?listType=playlist', productions)
        self.assertIn('list=OLAK5uy_nSF4VIz-_eiFTXW-rjEF7U6ByE-bJES9U', productions)
        self.assertIn('https://music.youtube.com/playlist?list=OLAK5uy_nSF4VIz-_eiFTXW-rjEF7U6ByE-bJES9U', productions)
        self.assertIn('claudiosecco%2Fmixagem-orquestral', productions)
        self.assertIn('href="https://soundcloud.com/claudiosecco/mixagem-orquestral"', productions)
        self.assertIn('Spitfire Academy', productions)
        self.assertIn('youtube-nocookie.com/embed/UqTfI5Xpwzk', productions)
        self.assertIn('href="https://www.youtube.com/watch?v=UqTfI5Xpwzk"', productions)
        self.assertIn('claudiosecco%2Fsets%2Facoustic-on-the-rocks-volume-1', productions)
        self.assertIn('href="https://soundcloud.com/claudiosecco/sets/acoustic-on-the-rocks-volume-1"', productions)
        self.assertIn('claudiosecco%2Fsets%2Facousticcuts', productions)
        self.assertIn('href="https://soundcloud.com/claudiosecco/sets/acousticcuts"', productions)
        self.assertIn('https://www.instagram.com/reel/DdSGUNQBOwA/', productions)
        self.assertIn('https://wa.me/5579981717692', home)
        for page in (home, gallery, productions):
            self.assertIn('mailto:claudio@salaharmonica.com.br', page)

if __name__ == '__main__':
    unittest.main()
