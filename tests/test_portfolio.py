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
        self.aria_labels = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("aria-label"):
            self.aria_labels.append(attrs["aria-label"])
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
                ordered_paths = ("/", "/about/", "/utility/", "/presentation/")
                positions = [
                    page.links.index("https://vikasrajput.github.io" + path)
                    for path in ordered_paths
                ]
                self.assertEqual(positions, sorted(positions))
                for label in ("Breadcrumb", "Change theme", "GitHub", "LinkedIn", "RSS"):
                    self.assertIn(label, page.aria_labels)
                self.assertIn("https://vikasrajput.github.io/images/Author.jpg", page.images)
                self.assertTrue(any(style.startswith("portfolio.css") for style in page.styles))
                self.assertTrue(any(script.startswith("portfolio-theme.js") for script in page.scripts))


if __name__ == "__main__":
    unittest.main()
