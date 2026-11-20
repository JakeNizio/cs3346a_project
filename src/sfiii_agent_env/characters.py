from __future__ import annotations

# Raw in-game IDs used by sfiii3n / MAMEToolkit / sfiii-gym.
CHAR_ID_TO_NAME: dict[int, str] = {
    0: "Gill",
    1: "Alex",
    2: "Ryu",
    3: "Yun",
    4: "Dudley",
    5: "Necro",
    6: "Hugo",
    7: "Ibuki",
    8: "Elena",
    9: "Oro",
    10: "Yang",
    11: "Ken",
    12: "Sean",
    13: "Urien",
    14: "Gouki",
    16: "Chun-Li",
    17: "Makoto",
    18: "Q",
    19: "Twelve",
    20: "Remy",
}

CHAR_NAME_TO_ID: dict[str, int] = {name: i for i, name in CHAR_ID_TO_NAME.items()}


def char_name(raw_id: int) -> str:
    return CHAR_ID_TO_NAME.get(int(raw_id), f"unknown_{raw_id}")
