#!/usr/bin/env python3
"""Submit the deployed sitemap URL set to IndexNow after a Pages deployment."""

from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://api.indexnow.org/indexnow"


def fetch_text(url: str, *, user_agent: str, timeout: int = 30) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": user_agent})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"{url} returned HTTP {response.status}")
        return response.read().decode("utf-8")


def sitemap_urls(origin: str) -> list[str]:
    sitemap = fetch_text(
        f"{origin}/sitemap.xml",
        user_agent="Awesome-MLLM-MSA-IndexNow/1.0",
    )
    urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
    if not urls:
        raise RuntimeError("The deployed sitemap contains no <loc> entries")
    return urls


def key_location(origin: str) -> tuple[str, str]:
    key_files = [
        path for path in (ROOT / "web" / "root").glob("*.txt")
        if re.fullmatch(r"[A-Za-z0-9]{8,128}", path.stem)
    ]
    if len(key_files) != 1:
        raise RuntimeError(f"Expected exactly one IndexNow key file, found {len(key_files)}")
    key = key_files[0].stem
    return key, f"{origin}/{key_files[0].name}"


def submit(origin: str, retries: int, delay_seconds: int) -> int:
    parsed = urlparse(origin)
    if parsed.scheme != "https" or not parsed.netloc:
        raise RuntimeError("Origin must be an absolute HTTPS URL")

    key, key_url = key_location(origin)
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            urls = sitemap_urls(origin)
            payload = {
                "host": parsed.netloc,
                "key": key,
                "keyLocation": key_url,
                "urlList": urls,
            }
            request = urllib.request.Request(
                ENDPOINT,
                data=json.dumps(payload, separators=(",", ":")).encode("utf-8"),
                headers={
                    "Content-Type": "application/json; charset=utf-8",
                    "User-Agent": "Awesome-MLLM-MSA-IndexNow/1.0",
                },
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                if response.status not in {200, 202}:
                    raise RuntimeError(f"IndexNow returned HTTP {response.status}")
            print(f"IndexNow accepted {len(urls)} URLs (HTTP {response.status})")
            return len(urls)
        except (OSError, RuntimeError, urllib.error.URLError, urllib.error.HTTPError) as error:
            last_error = error
            if attempt < retries:
                print(f"IndexNow attempt {attempt}/{retries} failed: {error}. Retrying...")
                time.sleep(delay_seconds)
    raise RuntimeError(f"IndexNow failed after {retries} attempts: {last_error}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--origin", required=True, help="Deployed HTTPS site origin")
    parser.add_argument("--retries", type=int, default=6)
    parser.add_argument("--delay", type=int, default=5)
    args = parser.parse_args()
    submit(args.origin.rstrip("/"), args.retries, args.delay)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
