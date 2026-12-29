"""Public HTTP checks. No login, cookies, form submissions or customer records."""
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.parse import urlparse
import os
from pathlib import Path
import re
import sys

checks = {"/": r"<title>Carver", "/pricing": r"<title>Carver pricing",
          "/support": r"<title>Contact Carver", "/terms": r"payment",
          "/privacy": r"personal|privacy"}
rows = []
failed = False
for path, marker in checks.items():
    url = "https://meetcarver.com" + path
    try:
        req = Request(url, headers={"User-Agent": "CarverPublicPageCheck/1.0"})
        with urlopen(req, timeout=15) as page:
            target = urlparse(page.url)
            html = page.read(2_000_000).decode("utf-8", "replace")
            ok = (page.status == 200 and target.scheme == 'https' and
                  target.hostname in ('meetcarver.com', 'www.meetcarver.com') and
                  target.path.rstrip('/') == path.rstrip('/') and
                  page.headers.get_content_type() == "text/html" and
                  bool(re.search(marker, html, re.I)))
            result = f"HTTP {page.status}, " + ("marker found" if ok else "check failed")
    except Exception as error:
        ok, result = False, type(error).__name__
    rows.append(f"| [{path}]({url}) | {result} |")
    failed |= not ok
report = "\n".join(["## Public page check", "", datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "", "| Page | Result |", "|---|---|", *rows, "",
                    "This does not test the app, inboxes, bookings or payments.", ""])
print(report)
if os.getenv("GITHUB_STEP_SUMMARY"):
    Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(report)
sys.exit(int(failed))
