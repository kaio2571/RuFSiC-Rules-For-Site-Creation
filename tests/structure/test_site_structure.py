"""Smoke tests for the canonical RuFSiC directory layout."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


class SiteStructureTests(unittest.TestCase):
    def test_pages_are_separate_directories(self) -> None:
        self.assertTrue((ROOT / "pages/home/index.html").is_file())
        self.assertTrue((ROOT / "pages/about/index.html").is_file())
        self.assertFalse((ROOT / "saiba-mais.html").exists())

    def test_shared_and_page_styles_are_separated(self) -> None:
        self.assertTrue((ROOT / "styles/shared/tokens.css").is_file())
        self.assertTrue((ROOT / "styles/components/site-header.css").is_file())
        self.assertTrue((ROOT / "styles/pages/home.css").is_file())
        self.assertTrue((ROOT / "styles/pages/about.css").is_file())

    def test_shared_components_are_modular(self) -> None:
        self.assertTrue((ROOT / "components/site-header/site-header.js").is_file())
        self.assertTrue((ROOT / "components/site-footer/site-footer.js").is_file())
        self.assertTrue((ROOT / "modules/navigation/routes.js").is_file())


if __name__ == "__main__":
    unittest.main()
