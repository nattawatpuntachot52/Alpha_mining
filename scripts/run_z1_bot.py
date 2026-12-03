"""Launch Plan Z1 with the B-206 Hooke spring 5m signal and existing grid/TP settings."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import webbrowser

ROOT = Path(__file__).resolve().parents[1]
SRC_PYTHON = ROOT / "python"
if str(SRC_PYTHON) not in sys.path:
    sys.path.insert(0, str(SRC_PYTHON))

from alpha_mining.live_z1.web_app import create_app_server  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Plan Z1 (B-206 signal, Hooke spring 5m) local trading web UI")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8787, help="Bind port (default: 8787)")
    parser.add_argument("--data-dir", default="data/live_z1", help="Directory for Z1 SQLite ledger state")
    parser.add_argument("--no-browser", action="store_true", help="Do not auto-open the web browser")
    parser.add_argument(
        "--allow-remote",
        action="store_true",
        help="Explicitly allow binding a non-loopback host (unsafe without network firewall/reverse proxy auth)",
    )
    args = parser.parse_args(argv)

    loopback_hosts = {"127.0.0.1", "localhost", "::1"}
    if args.host.strip().lower() not in loopback_hosts and not args.allow_remote:
        parser.error(
            f"Refusing to bind non-loopback host {args.host!r} without --allow-remote (protect live trading endpoints)."
        )

    server, controller = create_app_server(
        host=args.host,
        port=args.port,
        data_dir=Path(args.data_dir),
    )
    url = f"http://{args.host}:{server.server_port}/"
    print(f"[Plan Z1] B-206 signal (Hooke spring 5m) dashboard running at {url}")
    print("[Plan Z1] API keys stay in RAM only (never written to disk). Press Ctrl+C to stop.")
    if not args.no_browser:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[Plan Z1] Shutting down...")
    finally:
        server.server_close()
        controller.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
