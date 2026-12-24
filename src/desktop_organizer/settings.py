"""保存桌面图标排列方向等本地设置。"""

from __future__ import annotations

import json
from pathlib import Path

LAYOUT_VERTICAL = "vertical"
LAYOUT_HORIZONTAL = "horizontal"
VALID_LAYOUTS = frozenset({LAYOUT_VERTICAL, LAYOUT_HORIZONTAL})


def default_settings_path() -> Path:
    return Path.home() / ".desktop_organizer" / "settings.json"


def load_layout(path: Path | None = None) -> str:
    target = default_settings_path() if path is None else path
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, TypeError):
        return LAYOUT_VERTICAL
    layout = data.get("layout") if isinstance(data, dict) else None
    if layout in VALID_LAYOUTS:
        return str(layout)
    return LAYOUT_VERTICAL


def save_layout(layout: str, path: Path | None = None) -> None:
    if layout not in VALID_LAYOUTS:
        layout = LAYOUT_VERTICAL
    target = default_settings_path() if path is None else path
    target.parent.mkdir(parents=True, exist_ok=True)
    payload: dict[str, str] = {}
    try:
        existing = json.loads(target.read_text(encoding="utf-8"))
        if isinstance(existing, dict):
            payload.update({str(key): existing[key] for key in existing if isinstance(existing[key], str)})
    except (OSError, json.JSONDecodeError, TypeError):
        payload = {}
    payload["layout"] = layout
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
