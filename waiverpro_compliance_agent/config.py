from __future__ import annotations

import argparse
import os
from dataclasses import dataclass
from pathlib import Path


def _bool(value: str | bool | None, default: bool) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@dataclass(frozen=True)
class AgentConfig:
    site_url: str
    email: str
    password: str
    guidelines_pdf: Path
    output_dir: Path
    headless: bool
    timeout_ms: int
    extract_only: bool = False
    compare_only: bool = False

    @property
    def data_dir(self) -> Path:
        return self.output_dir / "data"

    @property
    def screenshots_dir(self) -> Path:
        return self.output_dir / "screenshots"


def load_env_file(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def parse_args(argv: list[str] | None = None) -> AgentConfig:
    project_root = Path.cwd()
    load_env_file(project_root / ".env")

    parser = argparse.ArgumentParser(description="Run the WaiverPro documentation compliance agent.")
    parser.add_argument("--site-url", default=os.getenv("SITE_URL", "https://white-cliff-0bca3ed00.1.azurestaticapps.net/"))
    parser.add_argument("--email", default=os.getenv("WAIVERPRO_EMAIL", "admin@gmail.com"))
    parser.add_argument("--password", default=os.getenv("WAIVERPRO_PASSWORD", "password"))
    parser.add_argument("--guidelines-pdf", default=os.getenv("GUIDELINES_PDF", r"C:\Users\PATTAN AZFAR\Downloads\WaiverPro-User-Guidelines.pdf"))
    parser.add_argument("--output-dir", default=os.getenv("OUTPUT_DIR", "outputs"))
    parser.add_argument("--headless", default=os.getenv("HEADLESS", "true"))
    parser.add_argument("--timeout-ms", type=int, default=int(os.getenv("TIMEOUT_MS", "30000")))
    parser.add_argument("--extract-only", action="store_true")
    parser.add_argument("--compare-only", action="store_true")
    args = parser.parse_args(argv)

    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = (project_root / output_dir).resolve()

    return AgentConfig(
        site_url=args.site_url.rstrip("/") + "/",
        email=args.email,
        password=args.password,
        guidelines_pdf=Path(args.guidelines_pdf),
        output_dir=output_dir,
        headless=_bool(args.headless, True),
        timeout_ms=args.timeout_ms,
        extract_only=args.extract_only,
        compare_only=args.compare_only,
    )
