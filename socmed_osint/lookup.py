"""Core OSINT lookup logic: checks public profile URLs for existence."""

from __future__ import annotations

import concurrent.futures
from dataclasses import dataclass
from typing import List, Optional

import requests

from .platforms import PLATFORMS


@dataclass
class ProfileResult:
    """Result of a single platform lookup."""

    platform: str
    url: str
    found: bool
    status_code: Optional[int] = None
    error: Optional[str] = None


class SocMedOSINT:
    """Passive social media profile lookup engine.

    Only performs HEAD/GET requests to public profile URLs.
    Does not authenticate, scrape private content, or bypass protections.
    """

    DEFAULT_TIMEOUT = 10
    DEFAULT_USER_AGENT = (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )

    def __init__(self, timeout: int = DEFAULT_TIMEOUT, max_workers: int = 8):
        self.timeout = timeout
        self.max_workers = max_workers
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": self.DEFAULT_USER_AGENT})

    def _check_platform(self, platform: dict, username: str) -> ProfileResult:
        url = platform["url_pattern"].format(username=username)
        try:
            response = self.session.get(
                url,
                timeout=self.timeout,
                allow_redirects=True,
            )
            # Basic heuristic: if we got a 200 and the page body mentions the
            # platform, treat it as a likely existing profile.
            found = (
                response.status_code == 200
                and platform["indicator"].lower() in response.text.lower()
            )
            return ProfileResult(
                platform=platform["name"],
                url=url,
                found=found,
                status_code=response.status_code,
            )
        except requests.RequestException as exc:
            return ProfileResult(
                platform=platform["name"],
                url=url,
                found=False,
                status_code=None,
                error=str(exc),
            )

    def lookup(self, username: str, platforms: Optional[List[str]] = None) -> List[ProfileResult]:
        """Look up a username across platforms.

        Args:
            username: Target username to search.
            platforms: Optional list of platform names to check. If None, all
                platforms are checked.

        Returns:
            List of ProfileResult objects sorted by platform name.
        """
        targets = PLATFORMS
        if platforms:
            target_names = {p.lower() for p in platforms}
            targets = [p for p in PLATFORMS if p["name"].lower() in target_names]

        results: List[ProfileResult] = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(self._check_platform, p, username): p["name"]
                for p in targets
            }
            for future in concurrent.futures.as_completed(futures):
                results.append(future.result())

        results.sort(key=lambda r: r.platform)
        return results

    def close(self) -> None:
        self.session.close()


def format_results(results: List[ProfileResult]) -> str:
    """Format lookup results as a human-readable string."""
    lines = []
    lines.append("=" * 60)
    lines.append("SOCIAL MEDIA OSINT LOOKUP RESULTS")
    lines.append("=" * 60)
    lines.append("")

    found_any = False
    for r in results:
        status = "FOUND" if r.found else "NOT FOUND / ERROR"
        marker = "[+]" if r.found else "[-]"
        lines.append(f"{marker} {r.platform:<20} {status}")
        lines.append(f"    URL: {r.url}")
        if r.status_code is not None:
            lines.append(f"    HTTP: {r.status_code}")
        if r.error:
            lines.append(f"    Error: {r.error}")
        lines.append("")
        if r.found:
            found_any = True

    lines.append("-" * 60)
    lines.append(f"Profiles found: {sum(1 for r in results if r.found)} / {len(results)}")
    lines.append("=" * 60)
    if not found_any:
        lines.append("No public profiles found for this username.")
    return "\n".join(lines)
