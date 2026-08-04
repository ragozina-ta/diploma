# -*- coding: utf-8 -*-
STAGE_ORDER = [
    ("motivation", "motivation"),
    ("actualization", "actualization"),
    ("difficulty", "difficulty"),
    ("project_build", "project-build"),
    ("project_realize", "project-realize"),
    ("primary", "primary"),
    ("self_control", "self-control"),
    ("inclusion", "inclusion"),
    ("reflection", "reflection"),
]


def st(**kwargs):
    out = []
    for key, sid in STAGE_ORDER:
        if key not in kwargs:
            continue
        val = kwargs[key]
        if val is None:
            continue
        if isinstance(val, tuple):
            strength, tip = val
        else:
            strength, tip = val, ""
        if tip == "—":
            tip = ""
        out.append({"id": sid, "strength": strength, "tip": tip})
    return out
