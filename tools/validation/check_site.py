#!/usr/bin/env python3
"""Whole-site static audit for RuFSiC. Uses only the Python standard library."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime, timezone
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = (
    "index.html",
    "pages/home/index.html",
    "pages/content/index.html",
    "pages/layouts/index.html",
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
    "styles/pages/content.css",
    "styles/pages/layouts.css",
    "styles/pages/about.css",
    "styles/utilities/accessibility.css",
    "components/site-header/site-header.js",
    "components/site-footer/site-footer.js",
    "modules/navigation/routes.js",
    "scripts/entries/site.js",
)

CSS_IMPORT_RE = re.compile(
    r"""@import\s+(?:url\(\s*)?(['"])(.*?)\1\s*\)?\s*;""",
    re.IGNORECASE,
)
CSS_URL_RE = re.compile(
    r"""url\(\s*(['"]?)(.*?)\1\s*\)""",
    re.IGNORECASE,
)
JS_STATIC_IMPORT_RE = re.compile(
    r"""\b(?:import|export)\s+(?:[\s\S]*?\s+from\s+)?['"]([^'"]+)['"]"""
)
JS_DYNAMIC_IMPORT_RE = re.compile(
    r"""\bimport\(\s*['"]([^'"]+)['"]\s*\)"""
)
JS_URL_RE = re.compile(
    r"""\bnew\s+URL\(\s*['"]([^'"]+)['"]\s*,\s*import\.meta\.url\s*\)"""
)
ROUTE_HREF_RE = re.compile(r"""\bhref\s*:\s*['"]([^'"]+)['"]""")
MEDIA_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".svg",
    ".mp4", ".webm", ".mov", ".mp3", ".ogg", ".opus", ".wav",
    ".woff", ".woff2", ".ttf", ".otf",
}
ASSET_BUDGETS = {
    ".png": 500 * 1024,
    ".jpg": 500 * 1024,
    ".jpeg": 500 * 1024,
    ".webp": 500 * 1024,
    ".avif": 500 * 1024,
    ".gif": 500 * 1024,
    ".svg": 100 * 1024,
}


@dataclass
class Finding:
    severity: str
    code: str
    message: str
    location: str = ""


@dataclass
class AuditResult:
    errors: list[Finding] = field(default_factory=list)
    warnings: list[Finding] = field(default_factory=list)
    checks: list[str] = field(default_factory=list)
    files_scanned: int = 0
    references_scanned: int = 0
    orphan_assets: list[str] = field(default_factory=list)

    def add_error(self, code: str, message: str, location: str = "") -> None:
        self.errors.append(Finding("HIGH", code, message, location))

    def add_warning(self, code: str, message: str, location: str = "") -> None:
        self.warnings.append(Finding("MEDIUM", code, message, location))


class DocumentParser(HTMLParser):
    """Collect local references, IDs and a few semantic HTML checks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[tuple[str, str, str]] = []
        self.ids: set[str] = set()
        self.duplicate_ids: set[str] = set()
        self.images_without_alt: list[str] = []
        self.h1_count = 0
        self.has_main = False
        self.title_count = 0
        self.has_title = False
        self.in_title = False
        self.title_text = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._handle_tag(tag, attrs)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._handle_tag(tag, attrs)

    def _handle_tag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.add(element_id)
            self.ids.add(element_id)

        if tag == "h1":
            self.h1_count += 1
        if tag == "main":
            self.has_main = True
        if tag == "title":
            self.title_count += 1
            self.in_title = True
            self.has_title = True
        if tag == "img" and "alt" not in values:
            self.images_without_alt.append(values.get("src") or "(src ausente)")

        for attribute in ("href", "src", "poster"):
            value = values.get(attribute)
            if value:
                self.references.append((tag, attribute, value))

        srcset = values.get("srcset")
        if srcset:
            for candidate in srcset.split(","):
                url = candidate.strip().split()[0] if candidate.strip() else ""
                if url:
                    self.references.append((tag, "srcset", url))

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data.strip()


def extract_css_references(source: str) -> set[str]:
    """Return @import and url() paths, excluding data/external URLs later."""
    references = {match.group(2).strip() for match in CSS_IMPORT_RE.finditer(source)}
    references.update(match.group(2).strip() for match in CSS_URL_RE.finditer(source))
    return {item for item in references if item}


def extract_js_references(source: str) -> set[str]:
    """Return relative static/dynamic imports and new URL(..., import.meta.url)."""
    refs: set[str] = set()
    for pattern in (JS_STATIC_IMPORT_RE, JS_DYNAMIC_IMPORT_RE, JS_URL_RE):
        refs.update(match.group(1) for match in pattern.finditer(source))
    return {
        item for item in refs
        if item.startswith(("./", "../", "/"))
    }


def resolve_local_reference(owner: Path, reference: str, root: Path = ROOT) -> Path | None:
    """Resolve a local URL against its source file; return None for non-local URLs."""
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith("//"):
        return None
    path_text = unquote(parsed.path)
    if not path_text:
        return owner.resolve() if parsed.fragment else None
    if path_text.startswith("/"):
        target = (root / path_text.lstrip("/")).resolve()
    else:
        target = (owner.parent / path_text).resolve()
    try:
        target.relative_to(root.resolve())
    except ValueError:
        return target  # Caller reports an escape from the repository root.
    if target.is_dir() or path_text.endswith("/"):
        return target / "index.html"
    if not target.exists() and not target.suffix:
        index_candidate = target / "index.html"
        if index_candidate.exists():
            return index_candidate
    return target


def parse_html(path: Path) -> DocumentParser:
    parser = DocumentParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser


def check_reference(
    owner: Path,
    reference: str,
    result: AuditResult,
    referenced_assets: set[Path],
    html_parsers: dict[Path, DocumentParser],
    root: Path,
) -> None:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith("//"):
        return
    if reference.startswith(("data:", "mailto:", "tel:", "javascript:")):
        return

    target = resolve_local_reference(owner, reference, root)
    if target is None:
        return
    result.references_scanned += 1

    try:
        target.relative_to(root.resolve())
    except ValueError:
        result.add_error("PATH_ESCAPE", f"Referência sai da raiz do projeto: {reference}", str(owner.relative_to(root)))
        return

    if not target.is_file():
        result.add_error("BROKEN_REFERENCE", f"Destino local não encontrado: {reference}", str(owner.relative_to(root)))
        return

    if target.suffix.lower() in MEDIA_SUFFIXES:
        referenced_assets.add(target.resolve())

    fragment = parsed.fragment
    if fragment:
        target_html = target if target.suffix.lower() in {".html", ".htm"} else None
        if target_html is None and target.name == "index.html":
            target_html = target
        if target_html:
            parser = html_parsers.get(target_html.resolve())
            if parser is None:
                parser = parse_html(target_html)
                html_parsers[target_html.resolve()] = parser
            if unquote(fragment) not in parser.ids:
                result.add_error("BROKEN_ANCHOR", f"Âncora #{fragment} não existe em {target_html.relative_to(root)}", str(owner.relative_to(root)))


def render_report(result: AuditResult) -> str:
    sha = os.environ.get("GITHUB_SHA", "not-provided")
    event = os.environ.get("GITHUB_EVENT_NAME", "local")
    ref = os.environ.get("GITHUB_REF", "local")
    status = "FAIL" if result.errors else "PASS"
    lines = [
        "# RuFSiC — Site Audit",
        "",
        f"- **Status:** {status}",
        f"- **SHA:** `{sha}`",
        f"- **Evento:** `{event}`",
        f"- **Ref:** `{ref}`",
        f"- **UTC:** {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        f"- **Arquivos lidos:** {result.files_scanned}",
        f"- **Referências locais verificadas:** {result.references_scanned}",
        f"- **Erros:** {len(result.errors)}",
        f"- **Avisos:** {len(result.warnings)}",
        "",
        "## Verificações",
    ]
    lines.extend(f"- PASS — {check}" for check in result.checks)
    if result.errors:
        lines.extend(["", "## Erros"])
        for finding in result.errors:
            location = f" — `{finding.location}`" if finding.location else ""
            lines.append(f"- **{finding.severity} / {finding.code}:** {finding.message}{location}")
    if result.warnings:
        lines.extend(["", "## Avisos"])
        for finding in result.warnings:
            location = f" — `{finding.location}`" if finding.location else ""
            lines.append(f"- **{finding.severity} / {finding.code}:** {finding.message}{location}")
    lines.extend([
        "",
        "## Limites",
        "- Esta execução é estática; não substitui browser, leitor de tela, testes visuais ou verificação de deploy.",
        "- PASS significa somente que os checks automatizados listados foram aprovados para este SHA.",
        "",
    ])
    return "\n".join(lines)


def audit_site(root: Path = ROOT) -> AuditResult:
    result = AuditResult()
    root = root.resolve()
    referenced_assets: set[Path] = set()
    html_parsers: dict[Path, DocumentParser] = {}

    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            result.add_error("REQUIRED_FILE_MISSING", f"Arquivo obrigatório ausente: {relative}", relative)
    result.checks.append("arquivos canônicos obrigatórios")

    if (root / "saiba-mais.html").exists() or (root / "pages/saiba-mais.html").exists():
        result.add_error("PAGE_OUT_OF_PLACE", "A página Saiba mais deve viver apenas em pages/about/index.html")
    if not (root / "pages/about/index.html").is_file():
        result.add_error("ABOUT_PAGE_MISSING", "Página independente About não encontrada")
    if not (root / "pages/home/index.html").is_file():
        result.add_error("HOME_PAGE_MISSING", "Página independente Home não encontrada")
    result.checks.append("páginas independentes e localizações canônicas")

    html_files = sorted(root.rglob("*.html"))
    for html_file in html_files:
        if any(part in {".git", ".venv", "node_modules"} for part in html_file.parts):
            continue
        parser = parse_html(html_file)
        html_parsers[html_file.resolve()] = parser
        result.files_scanned += 1

        if html_file != root / "index.html":
            rel = html_file.relative_to(root).as_posix()
            if rel.startswith("pages/"):
                if not parser.has_title or not parser.title_text:
                    result.add_error("HTML_TITLE_MISSING", "Página sem título documentado", rel)
                if parser.h1_count != 1:
                    result.add_warning("HTML_H1_COUNT", f"Esperado um H1 principal; encontrado {parser.h1_count}", rel)
                source = html_file.read_text(encoding="utf-8")
                if 'lang="pt-BR"' not in source and "lang='pt-BR'" not in source:
                    result.add_error("HTML_LANG_MISSING", "Documento deve declarar lang=pt-BR", rel)
                if 'name="viewport"' not in source:
                    result.add_error("HTML_VIEWPORT_MISSING", "Meta viewport ausente", rel)
                if not parser.has_main:
                    result.add_error("HTML_MAIN_MISSING", "Página deve conter landmark main", rel)
                if 'href="#main-content"' not in source or 'id="main-content"' not in source:
                    result.add_warning("SKIP_LINK_MISSING", "Link de salto para o conteúdo principal ausente", rel)

        for duplicate in sorted(parser.duplicate_ids):
            result.add_error("DUPLICATE_ID", f"ID duplicado: {duplicate}", str(html_file.relative_to(root)))
        for image in parser.images_without_alt:
            result.add_error("IMAGE_ALT_MISSING", f"Imagem sem atributo alt: {image}", str(html_file.relative_to(root)))

        for _tag, _attribute, reference in parser.references:
            check_reference(html_file, reference, result, referenced_assets, html_parsers, root)

    result.checks.append("HTML: idioma, título, viewport, landmarks, IDs, alt, links e âncoras")

    css_files = sorted((root / "styles").rglob("*.css")) if (root / "styles").exists() else []
    css_sources: list[str] = []
    for css_file in css_files:
        source = css_file.read_text(encoding="utf-8")
        css_sources.append(source)
        result.files_scanned += 1
        for reference in extract_css_references(source):
            check_reference(css_file, reference, result, referenced_assets, html_parsers, root)
        if source.count("{") != source.count("}"):
            result.add_error("CSS_BRACE_MISMATCH", "Contagem de chaves CSS não corresponde", str(css_file.relative_to(root)))
    result.checks.append("CSS: @import, url() e balanceamento estrutural")

    js_roots = [root / "components", root / "modules", root / "scripts"]
    js_files = sorted(path for base in js_roots if base.exists() for path in base.rglob("*.js"))
    for js_file in js_files:
        source = js_file.read_text(encoding="utf-8")
        result.files_scanned += 1
        for reference in extract_js_references(source):
            check_reference(js_file, reference, result, referenced_assets, html_parsers, root)

    routes_file = root / "modules/navigation/routes.js"
    if routes_file.is_file():
        route_source = routes_file.read_text(encoding="utf-8")
        route_hrefs = ROUTE_HREF_RE.findall(route_source)
        page_files = sorted((root / "pages").glob("*/index.html"))
        for page in page_files:
            for reference in route_hrefs:
                check_reference(page, reference, result, referenced_assets, html_parsers, root)
    result.checks.append("JavaScript: imports relativos, módulos, assets e rotas em todas as páginas")

    all_assets = sorted(
        path for path in (root / "assets").rglob("*")
        if path.is_file() and path.suffix.lower() in MEDIA_SUFFIXES
    ) if (root / "assets").exists() else []
    for asset in all_assets:
        resolved = asset.resolve()
        if resolved not in referenced_assets:
            result.orphan_assets.append(asset.relative_to(root).as_posix())
            result.add_warning("ORPHAN_ASSET", "Asset não referenciado por HTML/CSS/JS/rotas", str(asset.relative_to(root)))
        budget = ASSET_BUDGETS.get(asset.suffix.lower())
        if budget and asset.stat().st_size > budget:
            result.add_warning(
                "ASSET_OVER_BUDGET",
                f"Arquivo tem {asset.stat().st_size} bytes; alvo {budget} bytes",
                str(asset.relative_to(root)),
            )
    result.checks.append("assets: referências, órfãos e budgets iniciais")

    main_css = root / "styles/main.css"
    if main_css.is_file():
        text = main_css.read_text(encoding="utf-8")
        if not re.search(r"site-header\s*,\s*site-footer\s*\{\s*display\s*:\s*block", text, re.IGNORECASE):
            combined = "\n".join(css_sources)
            if not re.search(r"site-header\s*,\s*site-footer\s*\{\s*display\s*:\s*block", combined, re.IGNORECASE):
                result.add_warning("CUSTOM_ELEMENT_DISPLAY", "site-header/site-footer sem display:block explícito")
        if not re.search(r"@import\s+url\(['\"]?\./shared/tokens\.css", text):
            result.add_error("CSS_ENTRY_MISSING_TOKENS", "styles/main.css não importa tokens.css")
    result.checks.append("contratos mínimos dos custom elements e CSS entry point")

    allowed_root_files = {"README.md", "WORKING_PROTOCOL.md", "index.html"}
    for item in root.iterdir():
        if item.is_file() and item.name not in allowed_root_files:
            result.add_warning("ROOT_FILE", "Arquivo não documentado na raiz; avaliar localização canônica", item.name)

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Salvar relatório Markdown neste caminho")
    args = parser.parse_args()

    result = audit_site()
    report = render_report(result)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    print(report)
    return 1 if result.errors else 0


if __name__ == "__main__":
    sys.exit(main())
