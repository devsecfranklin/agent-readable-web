#!/usr/bin/env python3
"""Assess a website's agent-readability, discovery manifests, DOM structure, and edge headers."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

DISCOVERY_ENDPOINTS = (
    "/robots.txt",
    "/sitemap.xml",
    "/llms.txt",
    "/llms-full.txt",
    "/.well-known/agent.json",
    "/.well-known/llms.json",
    "/index.json",
)

AI_CRAWLERS = ("gptbot", "claudebot", "anthropic-ai", "ccbot", "google-extended", "perplexitybot", "oai-searchbot")
USER_AGENT = "agent-readable-web-assessor/1.1 (+https://github.com/devsecfranklin/agent-readable-web)"


class _PageParser(HTMLParser):
    """Lightweight HTML extractor skipping nav/footer boilerplate."""

    def __init__(self, base_netloc: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base_netloc = base_netloc
        self.title: str = ""
        self.meta_description: str = ""
        self.headings: list[dict[str, str]] = []
        self.json_ld: list[str] = []
        self.discovery_links: list[dict[str, str]] = []
        self.internal_paths: set[str] = set()
        self.paragraphs: list[str] = []
        self.has_main: bool = False

        self._skip_depth = 0
        self._in_title = False
        self._in_heading: str | None = None
        self._heading_buf: list[str] = []
        self._in_json_ld = False
        self._json_ld_buf: list[str] = []
        self._in_p = False
        self._p_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t in ("nav", "footer"):
            self._skip_depth += 1
        elif t == "main" or attr_map.get("role", "").lower() == "main":
            self.has_main = True

        if t == "title":
            self._in_title = True
        elif t in ("h1", "h2", "h3") and self._skip_depth == 0:
            self._in_heading = t
            self._heading_buf = []
        elif t == "meta" and attr_map.get("name", "").lower() == "description":
            if not self.meta_description:
                self.meta_description = attr_map.get("content", "").strip()
        elif t == "script" and attr_map.get("type", "").lower() == "application/ld+json":
            self._in_json_ld = True
            self._json_ld_buf = []
        elif t == "p" and self._skip_depth == 0:
            self._in_p = True
            self._p_buf = []
        elif t == "link":
            rel = attr_map.get("rel", "").lower()
            ltype = attr_map.get("type", "").lower()
            href = attr_map.get("href", "").strip()
            if href and ("llms" in rel or "feed+json" in ltype or "manifest" in rel):
                self.discovery_links.append({"rel": rel, "type": ltype, "href": href})
        elif t == "a":
            href = attr_map.get("href", "").strip()
            if not href or href.startswith(("#", "mailto:", "tel:")):
                return
            parsed = urllib.parse.urlparse(href)
            if not parsed.netloc and href.startswith("/"):
                self.internal_paths.add(parsed.path or "/")
            elif parsed.netloc == self.base_netloc:
                self.internal_paths.add(parsed.path or "/")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("nav", "footer") and self._skip_depth > 0:
            self._skip_depth -= 1
        if t == "title":
            self._in_title = False
        elif t == self._in_heading:
            text = " ".join(" ".join(self._heading_buf).split())
            if text:
                self.headings.append({"level": t, "text": text})
            self._in_heading = None
        elif t == "script" and self._in_json_ld:
            raw = "".join(self._json_ld_buf).strip()
            if raw:
                self.json_ld.append(raw)
            self._in_json_ld = False
        elif t == "p" and self._in_p:
            text = " ".join(" ".join(self._p_buf).split())
            if len(text) >= 20:
                self.paragraphs.append(text)
            self._in_p = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._in_heading:
            self._heading_buf.append(data.strip())
        if self._in_json_ld:
            self._json_ld_buf.append(data)
        if self._in_p:
            self._p_buf.append(data.strip())


def fetch_url(url: str, timeout: int, read_body: bool = False) -> dict:
    """Fetch URL status, key headers, and optional decoded body."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT},
        method="GET" if read_body else "HEAD",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            body = resp.read().decode("utf-8", errors="replace") if read_body else ""
            return {
                "url": url,
                "final_url": resp.geturl(),
                "status": resp.status,
                "content_type": headers.get("content-type", ""),
                "acao": headers.get("access-control-allow-origin", ""),
                "cache_control": headers.get("cache-control", ""),
                "body": body,
                "error": "",
            }
    except urllib.error.HTTPError as exc:
        if not read_body and exc.code == 405:
            return fetch_url(url, timeout, read_body=True)
        headers = {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {}
        return {
            "url": url,
            "final_url": exc.geturl() or url,
            "status": exc.code,
            "content_type": headers.get("content-type", ""),
            "acao": headers.get("access-control-allow-origin", ""),
            "cache_control": headers.get("cache-control", ""),
            "body": "",
            "error": str(exc.reason),
        }
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        return {
            "url": url,
            "final_url": url,
            "status": 0,
            "content_type": "",
            "acao": "",
            "cache_control": "",
            "body": "",
            "error": str(exc),
        }


def parse_sitemap(xml_text: str, limit: int = 50) -> list[str]:
    """Extract up to `limit` <loc> URLs from a sitemap.xml body."""
    if not xml_text.strip():
        return []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    locs: list[str] = []
    for elem in root.iter():
        if elem.tag.endswith("loc") and elem.text:
            locs.append(elem.text.strip())
            if len(locs) >= limit:
                break
    return locs


def parse_robots(robots_text: str) -> dict:
    """Inspect robots.txt for Sitemap declarations and AI-crawler Disallow rules."""
    sitemaps: list[str] = []
    ai_blocks: list[str] = []
    current_agents: list[str] = []

    for raw_line in robots_text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = (p.strip() for p in line.split(":", 1))
        k_low = key.lower()
        if k_low == "sitemap" and val:
            sitemaps.append(val)
        elif k_low == "user-agent":
            current_agents = [val.lower()]
        elif k_low == "disallow" and val:
            for agent in current_agents:
                if agent in AI_CRAWLERS or (agent == "*" and val == "/"):
                    ai_blocks.append(f"{agent}: Disallow {val}")

    return {"sitemaps": sitemaps, "ai_blocks": ai_blocks}


def inspect_page(
    base_url: str, path: str, timeout: int, include_text: bool = False, max_chars: int = 500
) -> dict:
    """Fetch an HTML page and extract metadata, headings, JSON-LD, and internal links."""
    target = urllib.parse.urljoin(base_url.rstrip("/") + "/", path.lstrip("/"))
    res = fetch_url(target, timeout=timeout, read_body=True)
    parsed_base = urllib.parse.urlparse(base_url)
    parser = _PageParser(parsed_base.netloc)
    if res["status"] == 200 and "html" in res["content_type"].lower():
        parser.feed(res["body"])
    snippet = ""
    if include_text and parser.paragraphs:
        joined = " ".join(parser.paragraphs)
        snippet = joined[:max_chars].rstrip() + ("..." if len(joined) > max_chars else "")
    return {
        "path": path,
        "final_url": res["final_url"],
        "status": res["status"],
        "title": " ".join(parser.title.split()),
        "meta_description": parser.meta_description,
        "has_h1": any(h["level"] == "h1" for h in parser.headings),
        "has_main": parser.has_main,
        "headings": parser.headings,
        "json_ld_count": len(parser.json_ld),
        "discovery_links": parser.discovery_links,
        "internal_paths": sorted(parser.internal_paths),
        "text_snippet": snippet,
        "error": res["error"],
    }


def compute_gaps(endpoints: list[dict], pages: list[dict], robots_info: dict) -> list[dict]:
    """Produce a prioritized P0/P1/P2 gap list with soft-404 and DOM landmark checks."""
    ep_map = {e["endpoint"]: e for e in endpoints}
    gaps: list[dict] = []

    for path, label in (("/llms.txt", "Curated LLM index"), ("/llms-full.txt", "Consolidated LLM corpus")):
        ep = ep_map.get(path, {})
        status = ep.get("status", 0)
        if status != 200:
            gaps.append({"priority": "P0", "surface": path, "issue": f"Missing {label} (HTTP {status})"})
        elif "html" in ep.get("content_type", "").lower():
            gaps.append({"priority": "P0", "surface": path, "issue": f"Soft-404: {path} returned {ep.get('content_type')}"})
        elif path == "/llms.txt" and not ep.get("valid_content", True):
            gaps.append({"priority": "P0", "surface": path, "issue": "llms.txt lacks H1 heading (# ) or Markdown links"})

    agent_ep = ep_map.get("/.well-known/agent.json", {})
    if agent_ep.get("status") != 200:
        gaps.append({"priority": "P1", "surface": "/.well-known/agent.json", "issue": "Missing universal agent manifest"})
    elif "html" in agent_ep.get("content_type", "").lower() or not agent_ep.get("valid_content", True):
        gaps.append({"priority": "P1", "surface": "/.well-known/agent.json", "issue": "Invalid JSON or soft-404 on agent.json"})

    missing_acao = [e["endpoint"] for e in endpoints if e["status"] == 200 and e["acao"] != "*"]
    if missing_acao:
        gaps.append({"priority": "P1", "surface": ", ".join(missing_acao), "issue": "Missing Access-Control-Allow-Origin: * on live discovery endpoints"})

    if robots_info.get("ai_blocks"):
        gaps.append({"priority": "P1", "surface": "/robots.txt", "issue": f"AI crawler restrictions: {'; '.join(robots_info['ai_blocks'])}"})

    no_json_ld = [p["path"] for p in pages if p["status"] == 200 and p["json_ld_count"] == 0]
    if no_json_ld:
        gaps.append({"priority": "P2", "surface": ", ".join(no_json_ld), "issue": "No Schema.org JSON-LD blocks detected"})

    no_h1 = [p["path"] for p in pages if p["status"] == 200 and not p["has_h1"]]
    if no_h1:
        gaps.append({"priority": "P2", "surface": ", ".join(no_h1), "issue": "Missing <h1> landmark heading"})

    no_main = [p["path"] for p in pages if p["status"] == 200 and not p["has_main"]]
    if no_main:
        gaps.append({"priority": "P2", "surface": ", ".join(no_main), "issue": "Missing <main> semantic landmark"})

    home = next((p for p in pages if p["path"] == "/" and p["status"] == 200), None)
    if home and not any("llms" in d["rel"] for d in home["discovery_links"]):
        gaps.append({"priority": "P2", "surface": "/", "issue": 'Missing <link rel="llms" href="/llms.txt"> discovery tag'})

    return gaps


def assess_site(
    base_url: str,
    paths: list[str],
    timeout: int,
    include_text: bool = False,
    max_chars: int = 500,
    from_sitemap: int = 0,
) -> dict:
    """Run full discovery endpoint probe, sitemap check, and page inspection."""
    normalized = base_url.rstrip("/")
    endpoints: list[dict] = []
    sitemap_urls: list[str] = []
    robots_info: dict = {"sitemaps": [], "ai_blocks": []}

    for ep in DISCOVERY_ENDPOINTS:
        res = fetch_url(normalized + ep, timeout=timeout, read_body=True)
        valid_content = True
        if res["status"] == 200:
            body = res["body"]
            if ep == "/robots.txt":
                robots_info = parse_robots(body)
            elif ep == "/sitemap.xml":
                sitemap_urls = parse_sitemap(body)
            elif ep == "/llms.txt":
                valid_content = ("# " in body) and ("](" in body)
            elif ep.endswith(".json"):
                try:
                    json.loads(body)
                except json.JSONDecodeError:
                    valid_content = False

        endpoints.append(
            {
                "endpoint": ep,
                "status": res["status"],
                "final_url": res["final_url"],
                "content_type": res["content_type"],
                "acao": res["acao"],
                "cache_control": res["cache_control"],
                "valid_content": valid_content,
                "error": res["error"],
            }
        )

    target_paths = list(paths)
    if from_sitemap > 0 and sitemap_urls:
        seen = {p.rstrip("/") or "/" for p in target_paths}
        for u in sitemap_urls:
            p = urllib.parse.urlparse(u).path or "/"
            norm_p = p.rstrip("/") or "/"
            if norm_p not in seen:
                seen.add(norm_p)
                target_paths.append(p)
                if len(target_paths) >= len(paths) + from_sitemap:
                    break

    pages = [
        inspect_page(normalized, p, timeout=timeout, include_text=include_text, max_chars=max_chars)
        for p in target_paths
    ]
    gaps = compute_gaps(endpoints, pages, robots_info)
    return {
        "target": normalized,
        "endpoints": endpoints,
        "robots": robots_info,
        "sitemap_urls": sitemap_urls,
        "pages": pages,
        "gaps": gaps,
    }


def format_markdown(report: dict) -> str:
    """Render assessment report as concise GitHub-flavored Markdown."""
    lines = [
        f"# Site Assessment: {report['target']}",
        "",
        "## 1. Discovery Endpoints & Edge Headers",
        "",
        "| Endpoint | Status | Content-Type | ACAO (`*`) | Cache-Control |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for ep in report["endpoints"]:
        status = ep["status"] if ep["status"] else f"ERR ({ep['error']})"
        ct = ep["content_type"] or "—"
        acao = ep["acao"] or "missing"
        cc = ep["cache_control"] or "—"
        lines.append(f"| `{ep['endpoint']}` | {status} | `{ct}` | `{acao}` | `{cc}` |")

    robots = report.get("robots", {})
    if robots.get("sitemaps") or robots.get("ai_blocks"):
        lines.extend(["", "### `robots.txt` Directives"])
        if robots.get("sitemaps"):
            lines.append(f"- **Sitemaps:** {', '.join(robots['sitemaps'])}")
        if robots.get("ai_blocks"):
            lines.append(f"- **AI Crawler Blocks:** {'; '.join(robots['ai_blocks'])}")

    if report["sitemap_urls"]:
        lines.extend(["", f"## 2. Sitemap URLs ({len(report['sitemap_urls'])} sampled)", ""])
        for u in report["sitemap_urls"]:
            lines.append(f"- {u}")

    lines.extend(["", "## 3. Page Structure & Schema Inspection", ""])
    for page in report["pages"]:
        lines.append(f"### `{page['path']}` (HTTP {page['status']})")
        lines.append(f"- **Title:** {page['title'] or '—'}")
        lines.append(f"- **Meta Description:** {page['meta_description'] or '—'}")
        lines.append(f"- **Landmarks:** `<h1>`: {'yes' if page['has_h1'] else 'no'} | `<main>`: {'yes' if page['has_main'] else 'no'} | **JSON-LD Blocks:** {page['json_ld_count']}")
        if page["discovery_links"]:
            d_links = ", ".join(f"{d['rel']} ({d['href']})" for d in page["discovery_links"])
            lines.append(f"- **Discovery `<link>` Tags:** {d_links}")
        else:
            lines.append("- **Discovery `<link>` Tags:** none")
        if page["headings"]:
            h_summary = "; ".join(f"{h['level']}: {h['text']}" for h in page["headings"][:25])
            lines.append(f"- **Headings (sample):** {h_summary}")
        if page["internal_paths"]:
            lines.append(f"- **Internal Paths ({len(page['internal_paths'])}):** {', '.join(f'`{p}`' for p in page['internal_paths'][:25])}")
        if page.get("text_snippet"):
            lines.append(f"- **Copy Snippet:** {page['text_snippet']}")
        lines.append("")

    if report.get("gaps"):
        lines.extend(["## 4. Prioritized Gaps", ""])
        for gap in report["gaps"]:
            lines.append(f"- **{gap['priority']}** (`{gap['surface']}`): {gap['issue']}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Assess a website's agent-readability, manifests, DOM structure, and edge headers."
    )
    parser.add_argument("url", help="Base URL of the site to assess (e.g., https://deffus.com)")
    parser.add_argument(
        "--paths",
        nargs="+",
        default=["/", "/services/"],
        help="Relative page paths to inspect (default: / /services/)",
    )
    parser.add_argument(
        "--from-sitemap",
        type=int,
        default=0,
        help="Also inspect up to N additional URLs discovered in sitemap.xml (default: 0)",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown)",
    )
    parser.add_argument("--timeout", type=int, default=8, help="HTTP timeout in seconds (default: 8)")
    parser.add_argument(
        "--include-text",
        action="store_true",
        help="Include a truncated body-copy snippet per inspected page",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=500,
        help="Maximum characters per page copy snippet when --include-text is set (default: 500)",
    )
    args = parser.parse_args()

    url = args.url if args.url.startswith(("http://", "https://")) else f"https://{args.url}"
    report = assess_site(
        url,
        args.paths,
        timeout=args.timeout,
        include_text=args.include_text,
        max_chars=args.max_chars,
        from_sitemap=args.from_sitemap,
    )

    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
