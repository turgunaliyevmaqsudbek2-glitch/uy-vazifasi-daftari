import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

import db

STATIC_DIR = Path(__file__).resolve().parent / "static"


class HomeworkHandler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, payload: object) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict | None:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return None
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def _parse_task_id(self, path: str) -> int | None:
        parts = [p for p in path.split("/") if p]
        if len(parts) >= 3 and parts[0] == "api" and parts[1] == "tasks":
            try:
                return int(parts[2])
            except ValueError:
                return None
        return None

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/tasks":
            self._send_json(200, db.list_tasks())
            return

        if parsed.path in ("/", "/index.html"):
            index_file = STATIC_DIR / "index.html"
            if not index_file.exists():
                self.send_error(404, "index.html topilmadi")
                return
            content = index_file.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
            return

        self.send_error(404, "Sahifa topilmadi")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/tasks":
            self.send_error(404, "Endpoint topilmadi")
            return

        data = self._read_json()
        if not data or not data.get("subject") or not data.get("description"):
            self._send_json(400, {"error": "Fan va topshiriq matni majburiy"})
            return

        task = db.add_task(
            subject=str(data["subject"]),
            description=str(data["description"]),
            due_date=data.get("due_date"),
        )
        self._send_json(201, task)

    def do_PATCH(self) -> None:
        parsed = urlparse(self.path)
        if not parsed.path.endswith("/toggle"):
            self.send_error(404, "Endpoint topilmadi")
            return

        task_id = self._parse_task_id(parsed.path)
        if task_id is None:
            self._send_json(400, {"error": "Noto'g'ri ID"})
            return

        task = db.toggle_task(task_id)
        if not task:
            self._send_json(404, {"error": "Vazifa topilmadi"})
            return
        self._send_json(200, task)

    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        task_id = self._parse_task_id(parsed.path)
        if task_id is None:
            self._send_json(400, {"error": "Noto'g'ri ID"})
            return

        deleted = db.delete_task(task_id)
        if not deleted:
            self._send_json(404, {"error": "Vazifa topilmadi"})
            return
        self._send_json(200, {"deleted": True})


def main() -> None:
    db.init_db()
    server = ThreadingHTTPServer(("127.0.0.1", 8000), HomeworkHandler)
    print("Uy vazifasi daftari ishga tushdi: http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer to'xtatildi.")
        server.server_close()


if __name__ == "__main__":
    main()
