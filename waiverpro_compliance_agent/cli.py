from __future__ import annotations

from .comparator import compare
from .config import parse_args
from .extractor import run_extraction
from .guide_parser import extract_guideline_text
from .io_utils import ensure_dirs, read_json, write_json
from .reporter import write_reports
from .schema import RouteCapture, UIElement


def main(argv: list[str] | None = None) -> None:
    config = parse_args(argv)
    ensure_dirs(config.output_dir, config.data_dir, config.screenshots_dir)

    if config.compare_only:
        captures = _load_captures(config.data_dir / "ui_state.json")
    else:
        captures = run_extraction(config)

    if config.extract_only:
        write_json(config.data_dir / "ui_state.json", captures)
        print(f"Extraction complete. UI state written to {config.data_dir / 'ui_state.json'}")
        return

    results = compare(captures)
    parsed_pages = _parsed_page_count(config.guidelines_pdf)
    paths = write_reports(config.output_dir, captures, results, config.guidelines_pdf, parsed_pages)
    print("Compliance run complete.")
    for name, path in paths.items():
        print(f"{name}: {path}")


def _load_captures(path):
    raw = read_json(path)
    captures: list[RouteCapture] = []
    for item in raw:
        elements = [UIElement(**element) for element in item.get("elements", [])]
        item = {key: value for key, value in item.items() if key != "elements"}
        captures.append(RouteCapture(**item, elements=elements))
    return captures


def _parsed_page_count(path):
    try:
        return len(extract_guideline_text(path))
    except Exception:
        return None


if __name__ == "__main__":
    main()
