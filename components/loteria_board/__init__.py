"""Custom zero-CDN Streamlit component for the instant-click 4x4 Lotería tabla."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

import streamlit.components.v1 as components

_COMPONENT_DIR = Path(__file__).parent
_loteria_board_func = components.declare_component(
    "loteria_board",
    path=str(_COMPONENT_DIR),
)


def loteria_board(
    cards: List[Dict[str, Any]],
    initial_marked: List[int],
    bean: str,
    round_id: int,
    can_claim: bool,
    cooldown_sec: float = 0.0,
    key: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """Render an interactive 4x4 Lotería board with 0ms manual bean placement.

    Returns dict:
        {"action": "sync" | "loteria", "marked": [0..15], "nonce": "..."}
    """
    return _loteria_board_func(
        cards=cards,
        initial_marked=initial_marked,
        bean=bean,
        round_id=round_id,
        can_claim=can_claim,
        cooldown_sec=round(cooldown_sec, 1),
        key=key,
        default=None,
    )
