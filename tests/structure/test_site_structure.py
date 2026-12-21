"""Smoke tests for the canonical RuFSiC directory layout."""
from pathlib import Path
import unittest

from tools.validation.check_site import (
    ROOT,
    audit_site,
    extract_css_references,
    extract_js_references,
    resolve_local_reference,
)


class SiteStructureTests(unittest.TestCase):
    def test_pages_are_separate_directories(self) -> None:
        for page in ("home", "content", "layouts", "about"):
            self.assertTrue((ROOT / f"pages/{page}/index.html").is_file())
            self.assertTrue((ROOT / f"pages/{page}/README.md").is_file())
        self.assertFalse((ROOT / "saiba-mais.html").exists())
        self.assertFalse((ROOT / "pages/saiba-mais.html").exists())

    def test_shared_and_page_styles_are_separated(self) -> None:
        self.assertTrue((ROOT / "styles/shared/tokens.css").is_file())
        self.assertTrue((ROOT / "styles/components/site-header.css").is_file())
        self.assertTrue((ROOT / "styles/components/layout-playground.css").is_file())
        for page in ("home", "content", "layouts", "about"):
            self.assertTrue((ROOT / f"styles/pages/{page}.css").is_file())

    def test_shared_components_and_routes_are_modular(self) -> None:
        self.assertTrue((ROOT / "components/site-header/site-header.js").is_file())
        self.assertTrue((ROOT / "components/site-footer/site-footer.js").is_file())
        self.assertTrue((ROOT / "components/layout-playground/layout-playground.js").is_file())
        self.assertTrue((ROOT / "modules/navigation/routes.js").is_file())
        self.assertTrue((ROOT / "scripts/entries/site.js").is_file())

    def test_layout_playground_contains_only_the_three_requested_modes(self) -> None:
        guide = (ROOT / "pages/layouts/index.html").read_text(encoding="utf-8")
        component = (ROOT / "components/layout-playground/layout-playground.js").read_text(encoding="utf-8")
        entry = (ROOT / "scripts/entries/site.js").read_text(encoding="utf-8")

        self.assertEqual(guide.count("<layout-playground>"), 1)
        self.assertIn("layout-playground.js", entry)
        for mode in ("grid", "flex", "inline-flex"):
            self.assertIn(f'data-layout-mode="{mode}"', component)
        self.assertIn("aria-pressed", component)
        self.assertIn("data-layout-preview", component)
        self.assertIn("data-layout-code", component)
        self.assertIn('display: grid;', component)
        self.assertIn('display: flex;', component)
        self.assertIn('display: inline-flex;', component)

    def test_layout_guide_styles_are_spacious_and_import_component_styles(self) -> None:
        css = (ROOT / "styles/pages/layouts.css").read_text(encoding="utf-8")
        self.assertIn('@import url("../components/layout-playground.css")', css)
        self.assertIn("grid-template-columns: minmax(0, 1fr) 224px", css)
        self.assertIn("max-width: 920px", css)

    def test_navigation_contains_the_content_library(self) -> None:
        source = (ROOT / "modules/navigation/routes.js").read_text(encoding="utf-8")
        self.assertIn('id: "content"', source)
        self.assertIn('label: "Conteúdos"', source)
        self.assertIn('id: "layouts"', source)

    def test_unrequested_home_and_content_sections_are_absent(self) -> None:
        home = (ROOT / "pages/home/index.html").read_text(encoding="utf-8")
        content = (ROOT / "pages/content/index.html").read_text(encoding="utf-8")

        self.assertNotIn('class="home-pillars"', home)
        self.assertNotIn("Do planejamento à experiência final", home)
        self.assertNotIn("Organização com propósito", home)
        self.assertNotIn("Visual que orienta", home)
        self.assertNotIn("Experiência verificável", home)
        self.assertIn('class="home-featured"', home)
        self.assertIn("Layouts e Estilização", home)

        self.assertNotIn('class="content-roadmap"', content)
        self.assertNotIn("Próximos temas", content)
        self.assertNotIn("Uma biblioteca em evolução", content)
        self.assertNotIn("Em planejamento", content)
        self.assertIn('class="content-library"', content)
        self.assertIn("Layouts e Estilização", content)

    def test_css_reference_extraction_handles_import_and_url(self) -> None:
        css = '''
        @import url("./shared/tokens.css");
        @font-face { src: url("../assets/fonts/local/site.woff2"); }
        .logo { background-image: url('../assets/images/brand/logo.png'); }
        '''
        self.assertEqual(
            extract_css_references(css),
            {
                "./shared/tokens.css",
                "../assets/fonts/local/site.woff2",
                "../assets/images/brand/logo.png",
            },
        )

    def test_javascript_reference_extraction_handles_imports_and_assets(self) -> None:
        source = '''
        import { routes } from "../../modules/navigation/routes.js";
        export { routes } from "./routes.js";
        const logo = new URL("../../assets/images/brand/logo.png", import.meta.url);
        const lazy = import("../lazy/feature.js");
        '''
        self.assertEqual(
            extract_js_references(source),
            {
                "../../modules/navigation/routes.js",
                "./routes.js",
                "../../assets/images/brand/logo.png",
                "../lazy/feature.js",
            },
        )

    def test_directory_route_resolves_to_its_index(self) -> None:
        owner = ROOT / "pages/about/index.html"
        resolved = resolve_local_reference(owner, "../home/")
        self.assertEqual(resolved, ROOT / "pages/home/index.html")

    def test_fragment_only_reference_resolves_to_same_document(self) -> None:
        owner = ROOT / "pages/about/index.html"
        self.assertEqual(resolve_local_reference(owner, "#main-content"), owner)

    def test_entire_site_static_audit_has_no_errors(self) -> None:
        result = audit_site(ROOT)
        self.assertEqual([], [(item.code, item.message) for item in result.errors])

    def test_every_page_has_skip_links_and_one_primary_heading(self) -> None:
        for page in ("home", "content", "layouts", "about"):
            source = (ROOT / f"pages/{page}/index.html").read_text(encoding="utf-8")
            self.assertIn('href="#main-content"', source)
            self.assertIn('id="main-content"', source)
            self.assertEqual(source.count("<h1"), 1, page)
        base_css = (ROOT / "styles/shared/base.css").read_text(encoding="utf-8")
        self.assertIn("site-header, site-footer", base_css)
        self.assertIn("display: block", base_css)


if __name__ == "__main__":
    unittest.main()
