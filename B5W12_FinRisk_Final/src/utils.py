
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def data_path(*parts: str) -> Path:
    return PROJECT_ROOT / "data" / Path(*parts)

def reports_path(*parts: str) -> Path:
    return PROJECT_ROOT / "reports" / Path(*parts)

def ensure_dir(p: Path | str) -> None:
    Path(p).mkdir(parents=True, exist_ok=True)
