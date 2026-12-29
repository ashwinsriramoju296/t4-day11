"""Tiny demo HTTP endpoint for the Kuwait deployment (stdlib only)."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.dirname(__file__))
from ingest import load_rows, site_readiness, SITE_INDICATORS, DEFAULT_PATH


def build_summary(path=None):
    rows = load_rows(path)
    rr = site_readiness(rows)
    return {
        "deployment": "kuwait-site-engineering",
        "dataset": "Kuwait - Infrastructure (World Bank via HDX)",
        "rows": len(rows),
        "site_indicators": list(SITE_INDICATORS.keys()),
        "readiness": rr,
    }


class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = {"status": "ok", "deployment": "kuwait"}
        elif self.path == "/summary":
            body = build_summary()
        else:
            self.send_response(404)
            self.end_headers()
            return
        data = json.dumps(body).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def run(port=8011, path=None):
    if path is None:
        path = os.environ.get("DATA_PATH")
    httpd = HTTPServer(("0.0.0.0", port), DemoHandler)
    print("serving on", port)
    httpd.serve_forever()


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8011)
    p.add_argument("--data", default=None)
    args = p.parse_args()
    if args.data:
        os.environ["DATA_PATH"] = args.data
    run(args.port)
