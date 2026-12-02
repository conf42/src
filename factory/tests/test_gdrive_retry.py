"""gdrive.Drive survives a slow Apps Script / Drive (2026-12-02: one 60 s read timeout killed a whole pass). Offline.
    python factory/tests/test_gdrive_retry.py   (from the src repo root)"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import requests  # noqa: E402
from factory import gdrive  # noqa: E402


class Resp:
    def __init__(self, code=200, body=None):
        self.status_code, self._b, self.text = code, body or {}, ""

    def json(self):
        return self._b

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code))


def main():
    fails = []

    def check(what, ok):
        print("%s  %s" % ("ok  " if ok else "FAIL", what))
        if not ok:
            fails.append(what)

    gdrive.time.sleep = lambda s: None
    feed_answers = [requests.ReadTimeout("slow"), Resp(503), Resp(200, {"ok": True, "access_token": "T", "workspace_id": "W"})]
    gdrive.requests.get = lambda url, timeout=None: (lambda a: (_ for _ in ()).throw(a) if isinstance(a, Exception) else a)(feed_answers.pop(0))
    d = gdrive.Drive(feed="https://example/exec?list=1")
    check("token fetched after a timeout and a 503", d.token == "T" and d.root == "W")

    seen = []

    def req(method, url, headers=None, timeout=None, **kw):
        seen.append((method, dict(headers), timeout))
        if len(seen) == 1:
            raise requests.ConnectionError("reset")
        return Resp(200, {"id": "x"})
    gdrive.requests.request = req
    d._call("GET", "https://x/files", headers={"Content-Type": "a/b"}, timeout=7)
    check("GET retried after a dropped connection", len(seen) == 2)
    check("retry keeps the caller's headers and timeout", seen[1][1].get("Content-Type") == "a/b" and seen[1][2] == 7)

    seen.clear()
    try:
        d._call("POST", "https://x/files")
        check("POST is not repeated blind", False)
    except requests.ConnectionError:
        check("POST is not repeated blind", len(seen) == 1)

    print("\n%d failed" % len(fails) if fails else "\nall ok")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
