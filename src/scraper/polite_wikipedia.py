"""Polite Wikipedia fetching and parsing helpers for Stage 3."""

from __future__ import annotations

import gzip
import json
import re
import time
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup


class PoliteWikipediaFetcher:
    def __init__(self, user_agent: str, pause_seconds: float = 1.0):
        self.user_agent = user_agent
        self.pause_seconds = pause_seconds
        self.session = requests.Session()
        self.session.headers["User-Agent"] = user_agent
        self._robots: dict[str, RobotFileParser] = {}

    def allowed(self, url: str) -> bool:
        parts = urlparse(url)
        root = f"{parts.scheme}://{parts.netloc}"
        if root not in self._robots:
            parser = RobotFileParser()
            response = self.session.get(root + "/robots.txt", timeout=30)
            if response.status_code in (401, 403):
                parser.disallow_all = True
            elif response.status_code >= 400:
                parser.allow_all = True
            else:
                parser.parse(response.text.splitlines())
            self._robots[root] = parser
        return self._robots[root].can_fetch(self.user_agent, url)

    def fetch(self, url: str):
        if not self.allowed(url):
            raise PermissionError(f"robots.txt disallows {url}")
        response = self.session.get(url, timeout=30)
        response.raise_for_status()
        time.sleep(self.pause_seconds)
        return response


def save_raw(source: str, name: str, payload: dict, root="data/bronze") -> Path:
    folder = Path(root) / f"source={source}" / f"ingest_date={date.today()}"
    folder.mkdir(parents=True, exist_ok=True)
    record = {"collected_at": datetime.now(timezone.utc).isoformat(), "payload": payload}
    path = folder / f"{name}.json.gz"
    with gzip.open(path, "wt", encoding="utf-8") as output:
        json.dump(record, output)
    return path


def lead_and_categories(html: str) -> tuple[str, list[str]]:
    soup = BeautifulSoup(html, "html.parser")
    body = soup.select_one("div.mw-parser-output")
    lead = ""
    if body is not None:
        for paragraph in body.find_all("p"):
            if paragraph.find_parent("table") or "mw-empty-elt" in paragraph.get("class", []):
                continue
            text = re.sub(r"\s+([.,:;)])", r"\1", paragraph.get_text(" ", strip=True))
            if len(text) > 30:
                lead = text
                break
    categories = [link.get_text(strip=True)
                  for link in soup.select("#mw-normal-catlinks ul li a")]
    return lead, categories
