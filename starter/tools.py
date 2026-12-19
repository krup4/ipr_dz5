import json
from pathlib import Path

SCHEDULE = json.loads(
    Path(__file__).with_name("schedule.json").read_text(encoding="utf-8")
)


def ping() -> str:
    """Проверить связь с сервером"""
    return "pong"


def lookup_club_room(club_id: str) -> str:
    """Найти аудиторию клуба по точному идентификатору"""
    # TODO: найдите клуб в SCHEDULE и верните аудиторию или «Клуб не найден»
    for el in SCHEDULE:
        if el.get("club_id") == club_id:
            return el.get("room")

    return "Клуб не найден"
