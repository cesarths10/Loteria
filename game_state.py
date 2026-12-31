"""Thread-safe shared game state for Team Lotería (Streamlit Community Cloud)."""

from __future__ import annotations

import random
import threading
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

from cards import CARDS_BY_ID, DECK

BEAN_OPTIONS: Dict[str, str] = {
    "🫘 Frijol": "🫘",
    "☕ Tinto": "☕",
    "🤖 RPA Bot": "🤖",
    "📊 SQL": "📊",
    "🥑 Aguacate": "🥑",
    "🦜 Quetzal": "🦜",
    "🔥 Prod Fire": "🔥",
    "🌮 Arepa/Taco": "🌮",
    "💀 Skeleton": "💀",
    "⭐ Star": "⭐",
}

FALSE_LOTERIA_COOLDOWN_SEC = 8.0
ROAST_BANNER_DURATION_SEC = 9.0

AUTO_SPEED_OPTIONS: Dict[str, float] = {
    "Chill (8s)": 8.0,
    "Fast (5s)": 5.0,
    "Chaos (2.5s)": 2.5,
    "Unhinged (1.5s)": 1.5,
}


@dataclass
class PlayerState:
    name: str
    bean: str = "🫘"
    board: List[int] = field(default_factory=list)  # 16 card IDs (4x4)
    marked: Set[int] = field(default_factory=set)   # indices 0..15 manually marked
    wins: int = 0
    false_calls: int = 0
    cooldown_until: float = 0.0
    last_seen: float = field(default_factory=time.time)
    last_loteria_nonce: str = ""


@dataclass
class AlertBanner:
    kind: str  # "false_loteria" | "info" | "win"
    title: str
    detail: str
    created_at: float = field(default_factory=time.time)


class LoteriaRoom:
    """Single shared multiplayer room living in @st.cache_resource."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.status: str = "lobby"  # "lobby" | "playing" | "won" | "deck_empty"
        self.round_id: int = 0
        self.hardcore_mode: bool = False  # False = Casual (2 card slivers), True = Hardcore (top card only)
        self.auto_deal: bool = False
        self.auto_interval: float = 2.5
        self.last_deal_ts: float = 0.0

        self.deck_order: List[int] = []
        self.dealt_ids: List[int] = []
        self.players: Dict[str, PlayerState] = {}  # key = normalized lowercase name

        self.winner_name: Optional[str] = None
        self.winner_board: List[int] = []
        self.winner_bean: str = "🫘"
        self.alert: Optional[AlertBanner] = None
        self.state_version: int = 1

    @staticmethod
    def _norm(name: str) -> str:
        return " ".join(name.strip().split()).lower()

    def _generate_unique_board(self, existing_sets: Set[Tuple[int, ...]]) -> List[int]:
        all_ids = [c.id for c in DECK]
        for _ in range(50):
            chosen = random.sample(all_ids, 16)
            sig = tuple(sorted(chosen))
            if sig not in existing_sets:
                existing_sets.add(sig)
                return chosen
        return random.sample(all_ids, 16)

    def register_or_reconnect_player(self, display_name: str, bean: str) -> PlayerState:
        clean_name = " ".join(display_name.strip().split())
        key = self._norm(clean_name)
        with self._lock:
            now = time.time()
            if key in self.players:
                player = self.players[key]
                player.bean = bean
                player.last_seen = now
                if not player.board and self.status in ("playing", "lobby"):
                    existing = {tuple(sorted(p.board)) for p in self.players.values() if p.board}
                    player.board = self._generate_unique_board(existing)
                return player

            existing = {tuple(sorted(p.board)) for p in self.players.values() if p.board}
            board = self._generate_unique_board(existing)
            player = PlayerState(
                name=clean_name,
                bean=bean,
                board=board,
                marked=set(),
                last_seen=now,
            )
            self.players[key] = player
            self.state_version += 1
            return player

    def touch_player(self, display_name: str) -> None:
        key = self._norm(display_name)
        with self._lock:
            if key in self.players:
                self.players[key].last_seen = time.time()

    def update_player_bean(self, display_name: str, bean: str) -> None:
        key = self._norm(display_name)
        with self._lock:
            if key in self.players:
                self.players[key].bean = bean
                self.players[key].last_seen = time.time()

    def remove_player(self, display_name: str) -> None:
        key = self._norm(display_name)
        with self._lock:
            if key in self.players:
                del self.players[key]
                self.state_version += 1

    def start_new_round(self, reshuffle_boards: bool = True) -> None:
        with self._lock:
            self.round_id += 1
            self.status = "playing"
            self.winner_name = None
            self.winner_board = []
            self.alert = None
            self.auto_deal = False

            all_ids = [c.id for c in DECK]
            self.deck_order = random.sample(all_ids, len(all_ids))
            self.dealt_ids = []
            self.last_deal_ts = time.time()

            existing: Set[Tuple[int, ...]] = set()
            for player in self.players.values():
                if reshuffle_boards or len(player.board) != 16:
                    player.board = self._generate_unique_board(existing)
                else:
                    existing.add(tuple(sorted(player.board)))
                player.marked = set()
                player.cooldown_until = 0.0
                player.last_loteria_nonce = ""

            # Deal card #1 right away so the stage is immediately alive!
            first_card = self.deck_order.pop(0)
            self.dealt_ids.append(first_card)
            self.last_deal_ts = time.time()
            self.state_version += 1

    def return_to_lobby(self) -> None:
        with self._lock:
            self.status = "lobby"
            self.auto_deal = False
            self.dealt_ids = []
            self.deck_order = []
            self.winner_name = None
            self.winner_board = []
            self.alert = None
            for player in self.players.values():
                player.marked = set()
                player.cooldown_until = 0.0
            self.state_version += 1

    def reset_all_scores(self) -> None:
        with self._lock:
            for player in self.players.values():
                player.wins = 0
                player.false_calls = 0
            self.state_version += 1

    def set_hardcore_mode(self, enabled: bool) -> None:
        with self._lock:
            if self.hardcore_mode != enabled:
                self.hardcore_mode = enabled
                self.state_version += 1

    def set_auto_deal(self, enabled: bool, interval: Optional[float] = None) -> None:
        with self._lock:
            if interval is not None:
                self.auto_interval = max(1.5, float(interval))
            if enabled and not self.auto_deal:
                self.last_deal_ts = time.time()
            self.auto_deal = enabled
            self.state_version += 1

    def deal_next_card(self) -> Optional[int]:
        with self._lock:
            if self.status != "playing":
                return None
            if not self.deck_order:
                self.status = "deck_empty"
                self.auto_deal = False
                self.state_version += 1
                return None
            card_id = self.deck_order.pop(0)
            self.dealt_ids.append(card_id)
            self.last_deal_ts = time.time()
            self.state_version += 1
            return card_id

    def tick(self) -> bool:
        """Server-authoritative Chaos Timer tick. Returns True if a card was auto-dealt."""
        with self._lock:
            now = time.time()
            # Expire stale roast alerts cleanly
            if self.alert and self.alert.kind == "false_loteria":
                if now - self.alert.created_at > ROAST_BANNER_DURATION_SEC:
                    self.alert = None

            if self.status != "playing" or not self.auto_deal:
                return False

            if now - self.last_deal_ts >= self.auto_interval:
                if not self.deck_order:
                    self.status = "deck_empty"
                    self.auto_deal = False
                    self.state_version += 1
                    return False
                card_id = self.deck_order.pop(0)
                self.dealt_ids.append(card_id)
                self.last_deal_ts = now
                self.state_version += 1
                return True
            return False

    def sync_marks(self, display_name: str, marked_indices: List[int]) -> None:
        key = self._norm(display_name)
        valid = {int(i) for i in marked_indices if isinstance(i, (int, float)) and 0 <= int(i) < 16}
        with self._lock:
            player = self.players.get(key)
            if not player:
                return
            player.marked = valid
            player.last_seen = time.time()

    def claim_loteria(
        self,
        display_name: str,
        marked_indices: List[int],
        nonce: str,
    ) -> Tuple[bool, str]:
        """Verify FULL BOARD (16/16) manual bean placement against actually dealt cards."""
        key = self._norm(display_name)
        valid = {int(i) for i in marked_indices if isinstance(i, (int, float)) and 0 <= int(i) < 16}
        now = time.time()

        with self._lock:
            player = self.players.get(key)
            if not player:
                return False, "Player not found in room."

            # Deduplicate repeated Streamlit reruns with same component nonce
            if nonce and player.last_loteria_nonce == nonce:
                return False, ""
            player.last_loteria_nonce = nonce

            player.marked = valid
            player.last_seen = now

            if self.status not in ("playing", "deck_empty"):
                return False, "No active round right now!"

            if now < player.cooldown_until:
                rem = int(player.cooldown_until - now) + 1
                return False, f"Chill! Cooldown active for {rem}s."

            # Win condition is ALWAYS full board (all 16 tiles)
            if len(valid) < 16:
                missing = 16 - len(valid)
                player.false_calls += 1
                player.cooldown_until = now + FALSE_LOTERIA_COOLDOWN_SEC
                msg = (
                    f"{player.name} slammed ¡LOTERÍA! with only {len(valid)}/16 beans! "
                    f"Still missing {missing} tile{'s' if missing != 1 else ''}! 😂"
                )
                self.alert = AlertBanner(
                    kind="false_loteria",
                    title="🚨 ¡FALSA LOTERÍA! 🚨",
                    detail=msg,
                    created_at=now,
                )
                self.state_version += 1
                return False, msg

            dealt_set = set(self.dealt_ids)
            uncalled_titles = [
                CARDS_BY_ID[cid].title
                for cid in player.board
                if cid not in dealt_set
            ]

            if uncalled_titles:
                player.false_calls += 1
                player.cooldown_until = now + FALSE_LOTERIA_COOLDOWN_SEC
                sample = ", ".join(f"'{t}'" for t in uncalled_titles[:3])
                extra = f" (+{len(uncalled_titles) - 3} more)" if len(uncalled_titles) > 3 else ""
                msg = (
                    f"BUSTED! {player.name} claimed ¡LOTERÍA!, but {sample}{extra} "
                    f"{'hasn’t' if len(uncalled_titles) == 1 else 'haven’t'} even been called yet! 💀"
                )
                self.alert = AlertBanner(
                    kind="false_loteria",
                    title="🚨 ¡FALSA LOTERÍA! 🚨",
                    detail=msg,
                    created_at=now,
                )
                self.state_version += 1
                return False, msg

            # LEGIT FULL-BOARD LOTERÍA!!
            player.wins += 1
            self.status = "won"
            self.auto_deal = False
            self.winner_name = player.name
            self.winner_board = list(player.board)
            self.winner_bean = player.bean
            self.alert = AlertBanner(
                kind="win",
                title=f"🎉 ¡LOTERÍA! {player.name.upper()} WINS! 🎉",
                detail=f"{player.name} filled all 16 cards in {len(self.dealt_ids)} draws!",
                created_at=now,
            )
            self.state_version += 1
            return True, self.alert.detail

    def snapshot(self, display_name: Optional[str] = None) -> Dict[str, Any]:
        """Thread-safe immutable snapshot for UI rendering."""
        with self._lock:
            now = time.time()
            players_summary = sorted(
                [
                    {
                        "name": p.name,
                        "bean": p.bean,
                        "wins": p.wins,
                        "false_calls": p.false_calls,
                        "marked_count": len(p.marked),
                        "active": (now - p.last_seen) < 45.0,
                    }
                    for p in self.players.values()
                ],
                key=lambda x: (-x["wins"], -x["marked_count"], x["name"].lower()),
            )

            me = None
            if display_name:
                p = self.players.get(self._norm(display_name))
                if p:
                    me = {
                        "name": p.name,
                        "bean": p.bean,
                        "board": list(p.board),
                        "marked": sorted(p.marked),
                        "wins": p.wins,
                        "false_calls": p.false_calls,
                        "cooldown_remaining": max(0.0, p.cooldown_until - now),
                    }

            time_to_next = 0.0
            if self.status == "playing" and self.auto_deal:
                time_to_next = max(0.0, self.auto_interval - (now - self.last_deal_ts))

            alert_dict = None
            if self.alert:
                alert_dict = {
                    "kind": self.alert.kind,
                    "title": self.alert.title,
                    "detail": self.alert.detail,
                    "age": now - self.alert.created_at,
                }

            return {
                "status": self.status,
                "round_id": self.round_id,
                "hardcore_mode": self.hardcore_mode,
                "auto_deal": self.auto_deal,
                "auto_interval": self.auto_interval,
                "time_to_next": time_to_next,
                "dealt_ids": list(self.dealt_ids),
                "total_cards": len(DECK),
                "remaining_cards": len(self.deck_order),
                "players": players_summary,
                "me": me,
                "winner_name": self.winner_name,
                "winner_board": list(self.winner_board),
                "winner_bean": self.winner_bean,
                "alert": alert_dict,
                "state_version": self.state_version,
            }
