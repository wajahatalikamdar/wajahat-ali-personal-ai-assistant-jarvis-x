from __future__ import annotations

import html
import re
import urllib.parse
import urllib.request
from datetime import datetime, timezone


class ResearchError(RuntimeError):
    pass


def search_web(query: str, limit: int = 5) -> list[dict]:
    if not query.strip():
        return []
    url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode({"q": query})
    request = urllib.request.Request(url, headers={"User-Agent": "JARVIS-X/0.1 (+local assistant)"})
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            page = response.read().decode("utf-8", errors="replace")
    except OSError as exc:
        raise ResearchError(f"Web research unavailable: {exc}") from exc
    results = []
    pattern = re.compile(r'class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.I | re.S)
    for match in pattern.finditer(page):
        link = html.unescape(match.group(1))
        title = re.sub(r"<.*?>", "", html.unescape(match.group(2))).strip()
        if "uddg=" in link:
            parsed = urllib.parse.parse_qs(urllib.parse.urlparse(link).query).get("uddg")
            link = parsed[0] if parsed else link
        results.append({"title": title, "url": link})
        if len(results) >= limit:
            break
    return [{"query": query, "retrieved_at": datetime.now(timezone.utc).isoformat(), **item} for item in results]
