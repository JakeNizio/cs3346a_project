from __future__ import annotations

from MAMEToolkit.emulator import Address

# Open address table for sfiii3n (MAME maincpu). Sources:
# - sfiii-gym / MAMEToolkit (health, wins, fighting, side, character)
# - peon2 fbneo-training-mode (timer, stun, meter) with 0x02 prefix
# - Jesuszilla cps3-hitboxes.lua (player base + 0x64 = pos_x)

ROM_FILENAME = "sfiii3n.zip"
ROM_SHA256 = "7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416"

# Player object bases (sfiii3)
P1_BASE = 0x02068C6C
P2_BASE = 0x02069104


def memory_addresses() -> dict[str, Address]:
    return {
        "fighting": Address("0x02011389", "u8"),
        "winsP1": Address("0x02011383", "u8"),
        "winsP2": Address("0x02011385", "u8"),
        "healthP1": Address("0x02068D0A", "s16"),
        "healthP2": Address("0x020691A2", "s16"),
        # sfiii-gym side addresses
        "sideP1": Address("0x02016B8E", "u8"),
        "sideP2": Address("0x02068C76", "u8"),
        "characterP1": Address("0x02011387", "u8"),
        "characterP2": Address("0x02011388", "u8"),
        # timer (FBNeo training mode 0x2011377)
        "timer": Address("0x02011377", "u8"),
        # stun bars
        "stunP1": Address("0x020695FD", "u8"),
        "stunP2": Address("0x02069611", "u8"),
        # super meter bar + stocks (FBNeo)
        "superBarP1": Address("0x020695B5", "u8"),
        "superStocksP1": Address("0x020695BE", "u8"),
        "superMaxBarP1": Address("0x020695B3", "u8"),
        "superMaxStocksP1": Address("0x020286AD", "u8"),
        # world X/Y (signed); distance = abs(x1 - x2)
        # Y from Jesuszilla cps3-hitboxes.lua (player base + 0x68 = pos_y).
        # Raw Y rises when airborne; ground ≈ min(y) while standing.
        "posXP1": Address(hex(P1_BASE + 0x64), "s16"),
        "posXP2": Address(hex(P2_BASE + 0x64), "s16"),
        "posYP1": Address(hex(P1_BASE + 0x68), "s16"),
        "posYP2": Address(hex(P2_BASE + 0x68), "s16"),
    }
