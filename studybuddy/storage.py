from pathlib import Path
from dataclasses import asdict
import json
from . import models

DEFAULT_DATA: dict[str, list | dict] = {
    "cards": [],
    "diary": [],
    "meta": {"version": "1.0"}}


def load_data(filename: str) -> list[models.Card]:
    """Loaded Data with run App"""
    result: list[models.Card] = []
    file_path: Path = data_path_check(filename)
    with file_path.open("r", encoding="utf-8") as f:
        raw_data: dict[str, object] = json.load(f)
        cards_raw: list[dict[str, object]] = raw_data["cards"]
    for card_data in cards_raw:
        result.append(card_from_dict(card_data))
    return result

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


def save_data(data: list[models.Card], filename: str) -> None:
    """Saved building DEFAULT_DATA"""
    cards_json: list[dict[str, object]] = []
    for card in data:
        cards_json.append(card_to_dict(card))
    data_dict: dict[str, object] = {
    "cards": cards_json,
    "diary": [],
    "meta": {"version": "1.0"},
}
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data_dict, f, ensure_ascii=False, indent=2)
        
def card_from_dict(data: dict[str, object]) -> models.Card:
    stats_data: dict[str, object] = data["stats"]
    result: models.Card = models.Card(
        id= data["id"],
        front= data["front"],
        back= data["back"],
        added_at= data["added_at"],
        source= data["source"],
        stats= models.CardStats(
            attempts= stats_data["attempts"],
            correct= stats_data["correct"],
            last_seen= stats_data["last_seen"]
        )
    )
    return result

def card_to_dict(card_data: models.Card) -> dict[str, object]:
    return asdict(card_data)