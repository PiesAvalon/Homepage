"""Check the published files before notifying IndexNow. Uses only Python's standard library."""

import json
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

DOCS = Path(__file__).resolve().parents[1] / "docs"
HOST = "jiatao.me"
HOME = f"https://{HOST}/"


def verify_public_file(name):
    url = HOME if name == "index.html" else HOME + name
    with urlopen(url, timeout=15) as response:
        if response.status != 200 or response.read() != (DOCS / name).read_bytes():
            raise SystemExit(f"Published content does not match this deployment: {url}")


def main():
    # This public proof of site ownership is served at /<key>.txt.
    keys = [p for p in DOCS.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    if len(keys) != 1 or keys[0].read_text().strip() != keys[0].stem:
        raise SystemExit("Expected one IndexNow file named after its key.")
    key = keys[0].stem
    sitemap = ElementTree.parse(DOCS / "sitemap.xml")
    urls = [node.text for node in sitemap.findall("{*}url/{*}loc")]
    if not urls or not all(url and url.startswith(HOME) for url in urls):
        raise SystemExit("The sitemap must list canonical URLs on jiatao.me.")

    for name in ("index.html", "robots.txt", "sitemap.xml", keys[0].name):
        verify_public_file(name)

    data = {"host": HOST, "key": key, "urlList": urls}
    request = Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with urlopen(request, timeout=20) as response:
        if response.status not in (200, 202):
            raise SystemExit(f"Unexpected IndexNow response: {response.status}")
        result = "received" if response.status == 200 else "received, key verification pending"
        print(f"IndexNow HTTP {response.status}: {len(urls)} URL(s) {result}.")


if __name__ == "__main__":
    try:
        main()
    except HTTPError as exc:
        raise SystemExit(f"{exc.url} returned HTTP {exc.code} {exc.reason}") from exc
