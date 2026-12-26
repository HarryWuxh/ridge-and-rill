"""Bedrock block state rotation shared by the archive and both delivery paths."""

import json
import re

CARD = ("north", "east", "south", "west")
DIR = re.compile(r'"([^"]+)"=("[^"]+"|true|false|-?\d+)')


def quarter(state):
    # Clockwise in plan (+X goes to +Z). Retain order, hinge, top/bottom and open bits.
    def change(m):
        name, raw = m.groups()
        if name == "pillar_axis":
            v = {'"x"': '"z"', '"z"': '"x"', '"y"': '"y"'}[raw]
        elif name == "minecraft:cardinal_direction":
            v = json.dumps(CARD[(CARD.index(json.loads(raw)) + 1) % 4])
        elif name == "weirdo_direction" or (name == "direction" and "trapdoor" in state):
            v = (2, 3, 1, 0)[int(raw)]
        elif name == "direction" and state.startswith(("bed ", "loom ")):
            v = (int(raw) + 1) % 4
        elif name == "facing_direction":
            v = (0, 1, 5, 4, 2, 3)[int(raw)]
        elif name == "ground_sign_direction":
            v = (int(raw) + 4) % 16
        elif any(k in name for k in ("direction", "axis", "rotation", "orientation", "facing")):
            raise ValueError("unsupported orientation: " + state)
        else:
            return m[0]
        return f'"{name}"={v}'

    return DIR.sub(change, state)
