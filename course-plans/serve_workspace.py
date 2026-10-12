"""Serve the course workspace with every Markdown file rendered as HTML."""

from __future__ import annotations

import argparse
import html
import io
import os
import secrets
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit

import markdown


WORKSPACE_ROOT = Path(__file__).resolve().parent.parent


class WorkspaceHandler(SimpleHTTPRequestHandler):
    """Render Markdown while serving the rest of the workspace as static files."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".md": "text/markdown; charset=utf-8",
    }

    def _requested_path(self) -> Path:
        """Resolve the request using the same safe URL normalization as the base handler."""
        return Path(super().translate_path(self.path)).resolve()

    def _is_safe_path(self, path: Path) -> bool:
        """Keep requests inside the workspace and hide Git data and real env files."""
        root = Path(self.directory).resolve()
        try:
            relative = path.relative_to(root)
        except ValueError:
            return False

        if ".git" in relative.parts:
            return False

        name = path.name.lower()
        safe_env_templates = {".env.example", ".env.sample", ".env.template"}
        if name == ".env" or (name.startswith(".env.") and name not in safe_env_templates):
            return False

        if name.endswith((".pem", ".key", ".p12", ".pfx")) or name in {
            "id_rsa",
            "id_ed25519",
        }:
            return False

        return True

    def do_GET(self) -> None:
        """Render Markdown requests; delegate other files to the static file handler."""
        path = self._requested_path()
        if not self._is_safe_path(path):
            self.send_error(404, "File not found")
            return

        query = parse_qs(urlsplit(self.path).query)
        is_raw_source = query.get("raw") == ["1"]
        if path.suffix.lower() == ".md" and not is_raw_source:
            self._send_markdown(path, head_only=False)
            return

        super().do_GET()

    def do_HEAD(self) -> None:
        """Return the same headers as GET without sending a response body."""
        path = self._requested_path()
        if not self._is_safe_path(path):
            self.send_error(404, "File not found")
            return

        query = parse_qs(urlsplit(self.path).query)
        is_raw_source = query.get("raw") == ["1"]
        if path.suffix.lower() == ".md" and not is_raw_source:
            self._send_markdown(path, head_only=True)
            return

        super().do_HEAD()

    def _send_markdown(self, path: Path, *, head_only: bool) -> None:
        """Convert one local Markdown file into a readable, self-contained page."""
        try:
            source = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            self.send_error(404, "File not found")
            return

        rendered = markdown.markdown(
            source,
            extensions=["extra", "sane_lists", "toc"],
            output_format="html5",
        )
        title = html.escape(path.name, quote=True)
        source_href = html.escape(urlsplit(self.path).path + "?raw=1", quote=True)
        nonce = secrets.token_urlsafe(18)
        page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>{title}</title>
  <link rel="stylesheet" href="/course-plans/theme.css?v=1">
  <script nonce="{nonce}" src="/course-plans/theme.js?v=1" defer></script>
  <style>
    :root {{ color-scheme: light; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #20242b; background: #f5f6f8; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; padding: 28px 18px 64px; }}
    main {{ width: min(940px, 100%); margin: 0 auto; padding: clamp(22px, 4vw, 48px); border: 1px solid #e4e7ec; border-radius: 14px; background: #fff; box-shadow: 0 2px 5px #1018280a; }}
    .toolbar {{ display: flex; justify-content: space-between; gap: 16px; margin: 0 0 24px; padding-bottom: 14px; border-bottom: 1px solid #eaecf0; color: #667085; font-size: 13px; }}
    h1, h2, h3, h4, h5, h6 {{ line-height: 1.3; }}
    h1 {{ margin-top: 0; font-size: clamp(27px, 4vw, 38px); letter-spacing: -.025em; }}
    h2 {{ margin-top: 34px; padding-bottom: 8px; border-bottom: 1px solid #eaecf0; }}
    p, li {{ font-size: 16px; line-height: 1.75; }}
    a {{ color: #175cd3; text-underline-offset: 3px; }}
    a:hover {{ color: #1849a9; }}
    img {{ max-width: 100%; height: auto; }}
    pre {{ overflow: auto; padding: 16px; border-radius: 8px; background: #f2f4f7; line-height: 1.55; }}
    code {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: .9em; }}
    :not(pre) > code {{ padding: 2px 5px; border-radius: 5px; background: #f2f4f7; }}
    blockquote {{ margin-left: 0; padding-left: 18px; border-left: 3px solid #d0d5dd; color: #475467; }}
    table {{ display: block; max-width: 100%; overflow-x: auto; border-collapse: collapse; }}
    th, td {{ padding: 8px 12px; border: 1px solid #d0d5dd; text-align: left; }}
    th {{ background: #f9fafb; }}
    @media (max-width: 600px) {{ body {{ padding: 0; }} main {{ padding: 22px 18px; border: 0; border-radius: 0; }} .toolbar {{ flex-wrap: wrap; }} }}
  </style>
</head>
<body>
  <main>
    <div class="toolbar">
      <a href="/">Workspace files</a>
      <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">Dark mode</button>
      <a href="{source_href}">View Markdown source</a>
    </div>
    <article>{rendered}</article>
  </main>
</body>
</html>
""".encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header(
            "Content-Security-Policy",
            f"default-src 'self'; img-src 'self' data: https:; style-src 'self' 'unsafe-inline'; "
            f"script-src 'nonce-{nonce}'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'",
        )
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        if not head_only:
            self.wfile.write(page)

    def list_directory(self, path: str) -> io.BytesIO:
        """Show a simple directory listing without exposing blocked files."""
        try:
            names = sorted(os.listdir(path), key=str.casefold)
        except OSError:
            self.send_error(404, "Directory listing unavailable")
            return io.BytesIO()

        display_path = html.escape(urlsplit(self.path).path)
        nonce = secrets.token_urlsafe(18)
        links = []
        for name in names:
            item = Path(path, name).resolve()
            if not self._is_safe_path(item):
                continue
            label = name
            href = quote(name, safe="")
            if item.is_dir():
                label += "/"
                href += "/"
            links.append(f'<li><a href="{href}">{html.escape(label)}</a></li>')

        page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light dark"><title>Workspace files</title>
<link rel="stylesheet" href="/course-plans/theme.css?v=1"><script nonce="{nonce}" src="/course-plans/theme.js?v=1" defer></script>
<style>body {{ margin: 0; padding: 28px 18px; color: #20242b; background: #f5f6f8; font: 16px/1.7 system-ui, sans-serif; }} main {{ max-width: 900px; margin: 0 auto; padding: 28px; border: 1px solid #e4e7ec; border-radius: 12px; background: white; }} a {{ color: #175cd3; }}</style></head>
<body><main><div class="toolbar"><a href="/">Workspace root</a><button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">Dark mode</button></div><h1>Workspace files</h1><p>{display_path}</p><ul>{''.join(links)}</ul></main></body></html>""".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header(
            "Content-Security-Policy",
            f"default-src 'self'; img-src 'self' data: https:; style-src 'self' 'unsafe-inline'; "
            f"script-src 'nonce-{nonce}'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'",
        )
        self.end_headers()
        return io.BytesIO(page)


def main() -> None:
    """Start the local rendered Markdown and static file server."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", help="Interface to bind (default: localhost only)")
    parser.add_argument("--port", type=int, default=8765, help="Port to serve on")
    parser.add_argument("--directory", type=Path, default=WORKSPACE_ROOT, help="Workspace directory to serve")
    args = parser.parse_args()

    directory = args.directory.resolve(strict=True)
    handler = partial(WorkspaceHandler, directory=str(directory))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Serving {directory} at http://{args.host}:{args.port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping workspace server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
