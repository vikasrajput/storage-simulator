import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "simulators"
PAGES = ("index.html", "blob-partition-simulator.html", "table-partition-simulator.html", "files-partition-simulator.html")


class PortfolioPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.images = []
        self.styles = []
        self.scripts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.links.append(attrs.get("href"))
        elif tag == "img":
            self.images.append(attrs.get("src"))
        elif tag == "link" and attrs.get("rel") == "stylesheet":
            self.styles.append(attrs.get("href"))
        elif tag == "script":
            self.scripts.append(attrs.get("src"))


class PortfolioTest(unittest.TestCase):
    def test_all_simulators_have_the_portfolio_shell(self):
        for filename in PAGES:
            with self.subTest(page=filename):
                page = PortfolioPage()
                page.feed((ROOT / filename).read_text(encoding="utf-8"))
                for path in ("/", "/presentation/", "/utility/", "/about/"):
                    self.assertIn("https://vikasrajput.github.io" + path, page.links)
                self.assertIn("https://vikasrajput.github.io/images/Author.jpg", page.images)
                self.assertIn("portfolio.css", page.styles)
                self.assertIn("portfolio-theme.js", page.scripts)


if __name__ == "__main__":
    unittest.main()
