#!/usr/bin/env python3
"""Produce a Cloudflare Pages static artifact from approved Forma sources.

The technical manual is not part of this site: the FormaSL language is not public
yet, and no build step reads its private repository. It fails closed on missing
assets, locale differences, or links to private sources.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import posixpath
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape as xml_escape

HERE = Path(__file__).resolve().parent.parent
DEFAULT_SITE = HERE / "public-src" / "site"
LOCALES = ("pt", "en")
# Kept in public-src/held until a native speaker reviews it. Its addresses lead to English meanwhile.
HELD = ("zh-CN",)
PAGES = {"index.html", "conceitos.html", "formasl.html"}
SITE_NAME = "Forma"
OG_IMAGE_PATH = "/assets/mineral-claro-02.webp"
OG_LOCALE = {"pt": "pt_BR", "en": "en_US"}
# Cloudflare injects the single beacon with its same-origin collector.
# A manual copy initializes first and bypasses that collector.
CSP_POLICY = (
    "default-src 'self'; "
    "script-src 'self' 'unsafe-inline' https://static.cloudflareinsights.com; "
    "style-src 'self' 'unsafe-inline'; "
    "img-src 'self' data:; "
    "font-src 'self' data:; "
    "connect-src 'self' https://cloudflareinsights.com https://*.cloudflareinsights.com; "
    "object-src 'none'; base-uri 'self'; form-action 'none'; "
    "frame-ancestors 'none'; upgrade-insecure-requests"
)


def canonical_suffix(rel_path: str) -> str:
    """Cloudflare Pages serves the canonical form without .html; index.html -> directory."""
    if rel_path.endswith("/index.html"):
        return rel_path[: -len("index.html")]
    if rel_path.endswith(".html"):
        return rel_path[: -len(".html")]
    return rel_path


def canonical_page_url(origin: str | None, rel_path: str) -> str | None:
    if not origin:
        return None
    return origin + "/" + canonical_suffix(rel_path)


def _extract_tag(markup: str, pattern: str) -> str | None:
    found = re.search(pattern, markup)
    if not found:
        return None
    return html.unescape(found.group(1)).strip() or None


def social_head_markup(origin: str, canonical_url: str, locale: str, markup: str,
                       og_type: str = "website") -> str:
    """Open Graph / Twitter metadata, derived only from existing page metadata."""
    title = _extract_tag(markup, r"<title[^>]*>(.*?)</title>")
    description = _extract_tag(markup, r'<meta\s+name="description"\s+content="([^"]*)"')
    image = origin + OG_IMAGE_PATH
    parts = [
        '<meta property="og:site_name" content="' + html.escape(SITE_NAME, quote=True) + '">',
        '<meta property="og:type" content="' + og_type + '">',
        '<meta property="og:url" content="' + html.escape(canonical_url, quote=True) + '">',
        '<meta property="og:image" content="' + html.escape(image, quote=True) + '">',
        '<meta property="og:locale" content="' + OG_LOCALE[locale] + '">',
    ]
    if title:
        parts.append('<meta property="og:title" content="' + html.escape(title, quote=True) + '">')
        parts.append('<meta name="twitter:title" content="' + html.escape(title, quote=True) + '">')
    if description:
        parts.append('<meta property="og:description" content="' + html.escape(description, quote=True) + '">')
        parts.append('<meta name="twitter:description" content="' + html.escape(description, quote=True) + '">')
    for alternate in LOCALES:
        if alternate != locale:
            parts.append('<meta property="og:locale:alternate" content="' + OG_LOCALE[alternate] + '">')
    parts.append('<meta name="twitter:card" content="summary_large_image">')
    parts.append('<meta name="twitter:image" content="' + html.escape(image, quote=True) + '">')
    return "\n".join(parts)


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_origin(origin: str | None) -> str | None:
    if not origin:
        return None
    parsed = urlsplit(origin)
    if parsed.scheme != "https" or not parsed.netloc or parsed.path not in ("", "/"):
        raise ValueError("--origin must be an HTTPS origin without path or query")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("--origin must not include credentials, query, or fragment")
    return origin.rstrip("/")


def copy_site(source: Path, dest: Path) -> None:
    required = [source / "index.html", source / "assets" / "style.css", source / "assets" / "main.js"]
    for item in required:
        if not item.is_file():
            raise FileNotFoundError(f"Approved site source is incomplete: {item}")
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source / "index.html", dest / "index.html")
    shutil.copytree(source / "assets", dest / "assets")
    expected_names = None
    for locale in LOCALES:
        locale_root = source / locale
        if not locale_root.is_dir():
            raise FileNotFoundError(f"Missing locale: {locale_root}")
        shutil.copytree(locale_root, dest / locale)
        pages = {p.relative_to(locale_root).as_posix() for p in locale_root.rglob("*.html")}
        if expected_names is None:
            expected_names = pages
        elif pages != expected_names:
            raise ValueError(f"Locale {locale} has a different URL surface")
        if pages != PAGES:
            raise ValueError(f"Locale {locale} should contain {sorted(PAGES)}; found {sorted(pages)}")


def update_site_html(out: Path, origin: str | None) -> int:
    count = 0
    for locale in LOCALES:
        for page in sorted((out / locale).rglob("*.html")):
            page_path = page.relative_to(out).as_posix()
            markup = page.read_text(encoding="utf-8")
            if origin:
                canonical = canonical_page_url(origin, page_path)
                assert canonical is not None
                page_dir = posixpath.dirname(page_path)
                hreflang_regex = re.compile(
                    r'(<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href=")([^"]+)(")')

                def absolutize(match: re.Match[str]) -> str:
                    lang = match.group(2)
                    href = match.group(3)
                    if href.startswith("http:") or href.startswith("https:"):
                        return match.group(0)
                    if lang == "x-default":
                        absolute = origin + "/"
                    else:
                        target_rel = posixpath.normpath(posixpath.join(page_dir, href))
                        absolute = origin + "/" + canonical_suffix(target_rel)
                    return match.group(1) + html.escape(absolute, quote=True) + match.group(4)

                markup = hreflang_regex.sub(absolutize, markup)
                anchor_href_regex = re.compile(r'(<a\b[^>]*\bhref=")([^"]+)(")')

                def canonical_anchor(match: re.Match[str]) -> str:
                    href = match.group(2)
                    if href.startswith(("http:", "https:", "#", "mailto:", "tel:", "data:", "javascript:")):
                        return match.group(0)
                    if href.startswith("/assets/"):
                        return match.group(0)
                    parsed = urlsplit(href)
                    path = parsed.path
                    if not path.endswith(".html"):
                        return match.group(0)
                    new_path = canonical_suffix(path) or "./"
                    suffix = (("?" + parsed.query) if parsed.query else "") + (("#" + parsed.fragment) if parsed.fragment else "")
                    return match.group(1) + new_path + suffix + match.group(3)

                markup = anchor_href_regex.sub(canonical_anchor, markup)
                if 'rel="canonical"' not in markup:
                    markup = markup.replace("</head>",
                        '<link rel="canonical" href="' + html.escape(canonical, quote=True) + '">\n</head>', 1)
                head_injection = social_head_markup(origin, canonical, locale, markup)
                markup = markup.replace("</head>", head_injection + "\n</head>", 1)
            page.write_text(markup, encoding="utf-8")
            count += 1
    return count


def redirect_rules() -> str:
    """Send every retired address to the page that now covers its subject."""
    lines = ["# Retired institutional pages: permanent."]
    targets = {
        "fundamentos": "conceitos", "arquitetura": "#arquitetura", "ecossistema": "",
        "documentacao": "formasl",
        "componente/agent": "#agente", "componente/*": "",
    }
    for locale in LOCALES:
        for old, new in targets.items():
            if old.endswith("*"):
                lines.append(f"/{locale}/{old} /{locale}/{new} 301")
                continue
            for suffix in ("", ".html"):
                lines.append(f"/{locale}/{old}{suffix} /{locale}/{new} 301")
    lines.append("# Translations awaiting review: temporary.")
    for locale in HELD:
        for page in ("conceitos", "formasl"):
            for suffix in ("", ".html"):
                lines.append(f"/{locale}/{page}{suffix} /en/{page} 302")
        lines.append(f"/{locale} /en/ 302")
        lines.append(f"/{locale}/* /en/ 302")
    lines.append("# The manual may return when the language is released: temporary.")
    for prefix, locale in (("/docs/en", "en"), ("/docs/zh-CN", "en"), ("/docs", "pt")):
        lines.append(f"{prefix} /{locale}/formasl 302")
        lines.append(f"{prefix}/* /{locale}/formasl 302")
    return "\n".join(lines) + "\n"


def add_cf_files(out: Path, origin: str | None) -> None:
    (out / "_redirects").write_text(redirect_rules(), encoding="utf-8")
    (out / "_headers").write_text(
        "/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
        "  Content-Security-Policy: " + CSP_POLICY + "\n"
        "/assets/*\n  Cache-Control: public, max-age=3600\n"
        "/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n",
        encoding="utf-8",
    )
    if origin:
        robots = (
            "# Public search and AI answers are permitted; training is not.\n"
            "User-agent: *\n"
            "Content-Signal: search=yes,ai-input=yes,ai-train=no\n"
            "Allow: /\n\n"
        )
        # Preserve the training-crawler restrictions previously managed by the zone.
        training_crawlers = (
            "Amazonbot", "Applebot-Extended", "Bytespider", "CCBot", "ClaudeBot",
            "Diffbot", "Google-Extended", "GPTBot", "omgili", "anthropic-ai",
            "Claude-Web", "cohere-ai", "MistralAI-Training", "meta-externalagent",
            "GoogleOther", "Baiduspider", "PetalBot", "AwarioSmartBot", "AwarioRssBot",
            "Google-CloudVertexBot", "QualifiedBot", "Cotoyogi", "ICC-Crawler",
            "atlassian-bot", "FishBot", "BorderxBot", "NavuBot", "SemrushBot-SWA",
            "WARDBot", "magpie-crawler", "KimiBot", "CitibotSiteCrawler",
        )
        for crawler in training_crawlers:
            robots += "User-agent: " + crawler + "\nDisallow: /\n\n"
        robots += "Sitemap: " + origin + "/sitemap.xml\n"
        add_sitemap(out, origin)
    else:
        robots = "User-agent: *\nDisallow: /\n"
    (out / "robots.txt").write_text(robots, encoding="utf-8")
    (out / "404.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex"><title>404 - Forma</title>'
        '<link rel="stylesheet" href="/assets/style.css"></head>'
        '<body style="background:#efe8dd;color:#192122"><main style="margin:14vh auto;padding:30px;max-width:700px">'
        '<a href="/">FORMA.</a><h1>404</h1><p>Pagina nao encontrada / Page not found</p>'
        '<p><a href="/pt/index.html">Portugues</a> &nbsp; <a href="/en/index.html">English</a></p>'
        '</main></body></html>', encoding="utf-8")


def add_sitemap(out: Path, origin: str) -> None:
    entries = []
    for locale in LOCALES:
        for p in sorted((out / locale).rglob("*.html")):
            rel = p.relative_to(out).as_posix()
            alternates = []
            for alt in LOCALES:
                alt_path = f"{alt}/{p.relative_to(out / locale).as_posix()}"
                alternate = f'{origin}/{canonical_suffix(alt_path)}'
                code = "pt-BR" if alt == "pt" else alt
                alternates.append('<xhtml:link rel="alternate" hreflang="' + code + '" href="' + xml_escape(alternate) + '"/>')
            entries.append("<url><loc>" + xml_escape(f"{origin}/{canonical_suffix(rel)}") + "</loc>" + "".join(alternates) + "</url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entries) + "\n</urlset>\n")
    (out / "sitemap.xml").write_text(xml, encoding="utf-8")


def run_validator(output: Path, release: bool) -> None:
    argv = [sys.executable, str(HERE / "scripts" / "validate.py"), str(output)]
    if release:
        argv.append("--release")
    subprocess.run(argv, check=True)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--public", type=Path, default=DEFAULT_SITE)
    p.add_argument("--out", type=Path, default=HERE / "dist")
    p.add_argument("--origin", help="Production HTTPS origin, without a path")
    p.add_argument("--release", action="store_true", help="Enforce production gates")
    p.add_argument("--translations-reviewed", action="store_true",
                   help="Owner sign-off: published translations reviewed by native speakers")
    args = p.parse_args()
    origin = validate_origin(args.origin)
    if args.release and (not origin or not args.translations_reviewed):
        raise ValueError("--release requires --origin and --translations-reviewed")
    out = args.out.resolve()
    if out.exists():
        shutil.rmtree(out)
    copy_site(args.public.resolve(), out)
    site_count = update_site_html(out, origin)
    add_cf_files(out, origin)
    manifest = {
        "artifact": "forma-cloudflare-pages",
        "status": "release_candidate" if args.release else "preview_candidate",
        "site_revision": "three-pages/2026-12",
        "docs_integrated": False,
        "pages_localized": site_count,
        "origin": origin,
        "translations_reviewed": args.translations_reviewed,
        "site_assets_sha256": {p.name: file_hash(p) for p in sorted((out / "assets").iterdir()) if p.is_file()},
        "build_time_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "notes": ["External Cloudflare deployment and real-device QA remain separate gates"],
    }
    (out / "RELEASE-MANIFEST.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    run_validator(out, args.release)
    print(json.dumps({"out": str(out), **manifest}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError, FileNotFoundError, subprocess.CalledProcessError) as error:
        print(f"BUILD ERROR: {error}", file=sys.stderr)
        raise SystemExit(2)
