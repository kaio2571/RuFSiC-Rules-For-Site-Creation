#!/usr/bin/env python3
"""Validate RuFSiC static-site structure and local asset references."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]


class ReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for key in ("href", "src"):
            value = values.get(key)
            if value:
                self.references.append(value)


def resolve_local(base: Path, reference: str) -> Path | None:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith(("#", "data:", "mailto:", "tel:", "javascript:")):
        return None
    path_text = unquote(parsed.path)
    if not path_text:
        return None
    target = (base / path_text).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target


def check_reference(base: Path, reference: str, owner: Path, errors: list[str]) -> None:
    target = resolve_local(base, reference)
    if target is not None and not target.exists():
        errors.append(f"{owner.relative_to(ROOT)} -> referência ausente: {reference}")


def main() -> int:
    errors: list[str] = []
    required = [
        "pages/home/index.html",
        "pages/about/index.html",
        "styles/main.css",
        "styles/shared/tokens.css",
        "styles/shared/reset.css",
        "styles/shared/base.css",
        "styles/shared/typography.css",
        "styles/shared/layout.css",
        "styles/components/site-header.css",
        "styles/components/site-footer.css",
        "styles/pages/home.css",
        "styles/pages/about.css",
        "components/site-header/site-header.js",
        "components/site-footer/site-footer.js",
        "modules/navigation/routes.js",
        "scripts/entries/site.js",
    ]
    for relative in required:
        if not (ROOT / relative).is_file():
            errors.append(f"arquivo obrigatório ausente: {relative}")

    if (ROOT / "saiba-mais.html").exists():
        errors.append("saiba-mais.html não deve ficar na raiz; use pages/about/index.html")

    html_files = [ROOT / "pages/home/index.html", ROOT / "pages/about/index.html"]
    for html_file in html_files:
        if not html_file.is_file():
            continue
        parser = ReferenceParser()
        parser.feed(html_file.read_text(encoding="utf-8"))
        for reference in parser.references:
            check_reference(html_file.parent, reference, html_file, errors)

    import_pattern = re.compile(r"""@import\s+(?:url\()?\s*["']([^"']+)["']""")
    for css_file in (ROOT / "styles").rglob("*.css"):
        text = css_file.read_text(encoding="utf-8")
        for reference in import_pattern.findall(text):
            check_reference(css_file.parent, reference, css_file, errors)

    js_import_pattern = re.compile(r"""(?:from\s*|import\s*)["']([^"']+\.js)["']""")
    for js_file in (ROOT / "components").rglob("*.js"):
        text = js_file.read_text(encoding="utf-8")
        for reference in js_import_pattern.findall(text):
            check_reference(js_file.parent, reference, js_file, errors)
    for js_file in (ROOT / "scripts").rglob("*.js"):
        text = js_file.read_text(encoding="utf-8")
        for reference in js_import_pattern.findall(text):
            check_reference(js_file.parent, reference, js_file, errors)

    if errors:
        print("RuFSiC validation: FAILED")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("RuFSiC validation: OK")
    print(f"- {len(required)} arquivos estruturais presentes")
    print("- duas páginas independentes encontradas")
    print("- referências locais HTML/CSS/JS verificadas")
    print("- nenhuma página Saiba mais solta na raiz")
    return 0


if __name__ == "__main__":
    sys.exit(main())
