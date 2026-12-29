"""Tiny demo HTTP endpoint for the Helsinki deployment (stdlib only)."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.dirname(__file__))
from ingest import load_rows, by_use, by_decade, total_floor_area, missing_energy


def build_summary(path=None):
    rows = load_rows(path)
    return {
        "deployment": "helsinki-digital-twin",
        "dataset": "3D models of Helsinki (Helsinki Region Infoshare)",
        "rows": len(rows),
        "by_use": by_use(rows),
        "by_decade": {str(k): v for k, v in sorted(by_decade(rows).items())},
        "total_floor_area_m2": total_floor_area(rows),
        "missing_energy_count": len(missing_energy(rows)),
    }


class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = {"status": "ok", "deployment": "helsinki"}
        elif self.path == "/summary":
            body = build_summary()
        else:
            self.send_response(404)
            self.end_headers()
            return
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def run(port=8013):
    httpd = HTTPServer(("0.0.0.0", port), DemoHandler)
    print("serving on", port)
    httpd.serve_forever()


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8013)
    p.add_argument("--data", default=None)
    args = p.parse_args()
    if args.data:
        os.environ["DATA_PATH"] = args.data
    run(args.port)
