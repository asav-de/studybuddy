from pathlib import Path
import json

DEFAULT_DATA: dict[str, list | dict] = {
    "cards": [],
    "diary": [],
    "meta": {"version": "1.0"}}


def load_data(filename: str) -> dict[str, object]:
    """Loaded Data with run App"""
    file_path: Path = data_path_check(filename)
    with file_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def data_path_check(filename: str) -> Path:
    """Check for Data Path if none or Error it makes new Default DEFAULT_DATA"""
    data_path: Path = Path(filename)
    if data_path.exists():
        try:
            with data_path.open("r", encoding="utf-8") as f:
                json.load(f)
        except (json.JSONDecodeError, ValueError):
            with data_path.open("w", encoding="utf-8") as f:
                json.dump(DEFAULT_DATA, f, ensure_ascii=False, indent=2)
    else:
        with open(filename, "x", encoding="utf-8") as f:
            json.dump(DEFAULT_DATA, f, ensure_ascii=False, indent=2)
    return data_path


def save_data(data: dict[str, object], filename: str) -> None:
    """Saved building DEFAULT_DATA"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
