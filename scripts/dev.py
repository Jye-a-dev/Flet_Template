"""Cross-platform development runner for Flet Web."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

from dotenv import load_dotenv


def _resolve_flet_executable() -> str:
    """Resolve the `flet` CLI executable inside the active Python environment."""
    bin_name = "flet.exe" if sys.platform == "win32" else "flet"
    venv_flet = Path(sys.executable).resolve().parent / bin_name
    if venv_flet.exists():
        return str(venv_flet)
    return shutil.which("flet") or "flet"


def main() -> None:
    """Load PORT from .env and start the Flet web server."""
    root_dir = Path(__file__).resolve().parent.parent
    load_dotenv(root_dir / ".env")

    port = os.getenv("PORT", "5000")
    os.environ["FLET_SERVER_PORT"] = port

    src_dir = str(root_dir / "src")
    existing_pythonpath = os.environ.get("PYTHONPATH", "")
    os.environ["PYTHONPATH"] = (
        f"{src_dir}{os.pathsep}{existing_pythonpath}" if existing_pythonpath else src_dir
    )

    cmd = [
        _resolve_flet_executable(),
        "run",
        "--web",
        "--port",
        port,
        str(root_dir / "src" / "main.py"),
    ]
    raise SystemExit(subprocess.call(cmd, cwd=str(root_dir)))


if __name__ == "__main__":
    main()
