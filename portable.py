"""Portable entry point: double-click starts the local server and opens the app window.

Frozen build uses this single exe twice:
  TarkovTasks.exe            -> launcher (probe port, start server, open window)
  TarkovTasks.exe --serve    -> the actual local web server
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
import webbrowser
from pathlib import Path
from urllib.request import urlopen

DEFAULT_PORT = 8765
CHROME_CANDIDATES = (
    Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Google/Chrome/Application/chrome.exe",
    Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")) / "Google/Chrome/Application/chrome.exe",
    Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe",
)


def app_root() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def _argument(name: str) -> str | None:
    prefix = name + "="
    for index, value in enumerate(sys.argv):
        if value == name and index + 1 < len(sys.argv):
            return sys.argv[index + 1]
        if value.startswith(prefix):
            return value[len(prefix):]
    return None


def port() -> int:
    return int(_argument("--port") or os.environ.get("TARKOV_TASKS_PORT", DEFAULT_PORT))


def _bind_stdio(root: Path) -> None:
    if sys.stdout is not None and sys.stderr is not None:
        return
    work = root / "work"
    work.mkdir(parents=True, exist_ok=True)
    stream = open(work / "server-console.log", "a", encoding="utf-8", buffering=1)
    sys.stdout = sys.stdout or stream
    sys.stderr = sys.stderr or stream


def serve() -> int:
    root = app_root()
    _bind_stdio(root)
    import web_server

    argv = [value for value in sys.argv[1:] if value != "--serve"]
    if _argument("--data-dir") is None:
        argv += ["--data-dir", str(root / "data")]
    return web_server.main(argv)


def _server_command(root: Path) -> list[str]:
    executable = [sys.executable]
    if not getattr(sys, "frozen", False):
        executable.append(str(Path(__file__).resolve()))
    return executable + [
        "--serve", "--data-dir", str(root / "data"), "--no-preload",
        "--no-browser", "--port", str(port()),
    ]


def _is_ready(url: str) -> bool:
    try:
        with urlopen(url + "api/state", timeout=1.5) as response:
            return response.status == 200
    except OSError:
        return False


def _error(message: str) -> None:
    try:
        import ctypes

        ctypes.windll.user32.MessageBoxW(None, message, "Tarkov Tasks", 0x10)
    except Exception:
        pass


def _log_tail(path: Path, limit: int = 600) -> str:
    try:
        text = path.read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return ""
    return text[-limit:]


def _open_window(url: str, root: Path) -> None:
    if os.environ.get("TARKOV_TASKS_NO_BROWSER") == "1":
        return
    profile = root / "chrome-profile"
    for chrome in CHROME_CANDIDATES:
        if chrome.is_file():
            subprocess.Popen([
                str(chrome), "--app=" + url, "--user-data-dir=" + str(profile),
                "--no-first-run", "--no-default-browser-check",
            ])
            return
    webbrowser.open(url)


def launch() -> int:
    root = app_root()
    url = f"http://127.0.0.1:{port()}/"
    if not _is_ready(url):
        work = root / "work"
        work.mkdir(exist_ok=True)
        with (work / "server.out.log").open("w", encoding="utf-8") as out, \
                (work / "server.err.log").open("w", encoding="utf-8") as err:
            process = subprocess.Popen(_server_command(root), cwd=root,
                                       creationflags=subprocess.CREATE_NO_WINDOW,
                                       stdout=out, stderr=err)
        ready = False
        for _ in range(180):
            if _is_ready(url):
                ready = True
                break
            if process.poll() is not None:
                break
            time.sleep(0.5)
        if not ready:
            detail = _log_tail(work / "server.err.log")
            _error("Tarkov Tasks 无法启动本地服务。\n" + detail)
            return 1
    _open_window(url, root)
    return 0


if __name__ == "__main__":
    raise SystemExit(serve() if "--serve" in sys.argv else launch())
