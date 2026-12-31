"""Team Lotería 2026 — Multiplayer Streamlit Edition."""

from __future__ import annotations

import html
from typing import Any, Dict, List

import streamlit as st

from cards import CARDS_BY_ID, DECK, get_deck_fingerprint, load_all_card_data_uris
from components.loteria_board import loteria_board
from game_state import AUTO_SPEED_OPTIONS, BEAN_OPTIONS, LoteriaRoom

st.set_page_config(
    page_title="Team Lotería 2026",
    page_icon="🎴",
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_resource
def get_room() -> LoteriaRoom:
    return LoteriaRoom()


@st.cache_resource
def get_card_uris(fingerprint: str) -> Dict[int, str]:
    return load_all_card_data_uris()


def get_secret(key: str, default: str) -> str:
    try:
        return str(st.secrets[key])
    except Exception:
        return default


TEAM_PASSCODE = get_secret("TEAM_PASSCODE", "TEAM2026")
HOST_PIN = get_secret("HOST_PIN", "9999")


def inject_global_css() -> None:
    st.markdown(
        """
        <style>
          .block-container {
            padding-top: 1.05rem !important;
            padding-bottom: 1.2rem !important;
            max-width: 1280px !important;
          }
          header[data-testid="stHeader"] {
            background: rgba(19, 20, 36, 0.72) !important;
            backdrop-filter: blur(8px);
          }

          /* Fiesta top header */
          .loteria-hero {
            background: linear-gradient(135deg, #1f2240 0%, #2a183b 52%, #192b3a 100%);
            border: 1.5px solid rgba(255, 183, 3, 0.42);
            border-radius: 16px;
            padding: 12px 18px;
            margin-bottom: 14px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 10px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.32);
          }
          .hero-brand {
            display: flex;
            align-items: center;
            gap: 12px;
          }
          .hero-title {
            font-size: 22px;
            font-weight: 900;
            letter-spacing: 0.05em;
            color: #FFB703;
            margin: 0;
            line-height: 1.1;
          }
          .hero-sub {
            font-size: 12px;
            color: rgba(255, 248, 235, 0.76);
            letter-spacing: 0.04em;
            margin-top: 2px;
          }
          .hero-badges {
            display: flex;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
          }
          .h-pill {
            padding: 4px 11px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 800;
            letter-spacing: 0.04em;
            background: rgba(255, 248, 235, 0.1);
            border: 1px solid rgba(255, 248, 235, 0.2);
            color: #FFF8EB;
          }
          .h-pill.gold {
            background: rgba(255, 183, 3, 0.18);
            border-color: rgba(255, 183, 3, 0.65);
            color: #FFD166;
          }
          .h-pill.hardcore {
            background: rgba(230, 57, 70, 0.24);
            border-color: rgba(230, 57, 70, 0.8);
            color: #FF8FA3;
          }
          .h-pill.casual {
            background: rgba(46, 196, 182, 0.2);
            border-color: rgba(46, 196, 182, 0.7);
            color: #7EF9EC;
          }

          /* Caller Card Stack (Casual 2-card sliver + Hardcore single card) */
          .caller-stage {
            background: linear-gradient(170deg, #1d2038 0%, #141628 100%);
            border: 2px solid rgba(255, 248, 235, 0.14);
            border-radius: 18px;
            padding: 14px 14px 16px 14px;
            box-shadow: 0 12px 28px rgba(0, 0, 0, 0.36);
            text-align: center;
          }
          .stage-meta {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            margin-bottom: 10px;
            font-size: 12px;
            font-weight: 800;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            color: rgba(255, 248, 235, 0.82);
          }

          .card-stack-wrap {
            position: relative;
            width: 100%;
            height: 368px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 4px auto 8px auto;
          }
          .lcard {
            background: #FFF8EB;
            border-radius: 14px;
            padding: 8px 8px 10px 8px;
            border: 3px solid var(--accent, #E63946);
            box-shadow: 0 14px 32px rgba(0, 0, 0, 0.55);
            width: 228px;
            position: absolute;
            transition: transform 0.22s ease, opacity 0.22s ease;
          }
          .lcard .art-box {
            position: relative;
            width: 100%;
            aspect-ratio: 3 / 4;
            border-radius: 8px;
            overflow: hidden;
            border: 2px solid rgba(26, 21, 35, 0.18);
            background: #1a1523;
          }
          .lcard .art-box img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
          }
          .lcard .cnum {
            position: absolute;
            top: 6px;
            left: 6px;
            background: rgba(255, 248, 235, 0.95);
            color: #1A1523;
            font-size: 12px;
            font-weight: 900;
            padding: 2px 7px;
            border-radius: 5px;
            border: 1px solid rgba(26, 21, 35, 0.3);
          }
          .lcard .ctitle {
            margin-top: 7px;
            font-size: 17px;
            font-weight: 900;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            color: #1A1523;
            line-height: 1.1;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
          }

          /* Layered slivers for Casual Mode */
          .lcard.prev-2 {
            z-index: 1;
            transform: translateX(-76px) translateY(8px) rotate(-8deg) scale(0.86);
            filter: brightness(0.62) saturate(0.85);
            opacity: 0.92;
          }
          .lcard.prev-1 {
            z-index: 2;
            transform: translateX(-38px) translateY(4px) rotate(-4deg) scale(0.93);
            filter: brightness(0.8) saturate(0.92);
            opacity: 0.97;
          }
          .lcard.top-card {
            z-index: 3;
            transform: translateX(18px) rotate(0.5deg) scale(1);
            animation: cardPop 0.2s cubic-bezier(0.2, 1.3, 0.4, 1);
          }
          .lcard.top-card.solo {
            transform: translateX(0px) rotate(0deg) scale(1.02);
          }

          @keyframes cardPop {
            0% { transform: translateX(26px) scale(0.92) rotate(3deg); opacity: 0.65; }
            100% { transform: translateX(18px) scale(1) rotate(0.5deg); opacity: 1; }
          }

          .prev-strip {
            margin-top: 4px;
            font-size: 12px;
            color: rgba(255, 248, 235, 0.72);
            font-weight: 700;
          }
          .prev-chip {
            display: inline-block;
            background: rgba(255, 248, 235, 0.1);
            border: 1px solid rgba(255, 248, 235, 0.18);
            border-radius: 999px;
            padding: 2px 9px;
            margin: 2px 3px;
            color: #FFE6A7;
            font-size: 11px;
          }

          /* Roast & Win Alert Banners */
          .roast-banner {
            background: linear-gradient(135deg, #9E2A2B 0%, #D62828 100%);
            border: 2px solid #FFB703;
            border-radius: 14px;
            padding: 10px 14px;
            margin-bottom: 12px;
            color: #FFF8EB;
            box-shadow: 0 8px 22px rgba(214, 40, 40, 0.45);
          }
          .roast-title {
            font-weight: 900;
            font-size: 15px;
            letter-spacing: 0.06em;
            color: #FFE66D;
          }
          .roast-detail {
            font-size: 13px;
            margin-top: 2px;
            font-weight: 600;
          }

          .dicho-box {
            background: rgba(255, 183, 3, 0.11);
            border-left: 4px solid #FFB703;
            border-radius: 8px;
            padding: 8px 11px;
            margin: 8px 0;
            text-align: left;
            font-size: 13px;
            color: #FFF2CC;
          }

          .win-hero {
            background: linear-gradient(135deg, #2a183b 0%, #590d22 48%, #9e2a2b 100%);
            border: 3px solid #FFB703;
            border-radius: 20px;
            padding: 22px 24px;
            text-align: center;
            margin-bottom: 18px;
            box-shadow: 0 14px 36px rgba(255, 183, 3, 0.25);
          }
          .win-hero h1 {
            margin: 0;
            color: #FFD166;
            font-size: 32px;
            font-weight: 900;
            letter-spacing: 0.06em;
          }
          .win-hero p {
            margin: 6px 0 0 0;
            color: #FFF8EB;
            font-size: 16px;
            font-weight: 700;
          }

          /* Winner 4x4 static display */
          .win-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 8px;
            max-width: 560px;
            margin: 0 auto;
          }
          .win-tile {
            position: relative;
            background: #FFF8EB;
            border-radius: 8px;
            padding: 4px;
            border: 2px solid var(--accent, #FFB703);
            text-align: center;
          }
          .win-tile img {
            width: 100%;
            aspect-ratio: 3/4;
            object-fit: cover;
            border-radius: 5px;
            display: block;
          }
          .win-tile .wt {
            font-size: 10px;
            font-weight: 900;
            color: #1A1523;
            text-transform: uppercase;
            margin-top: 2px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
          }
          .win-tile .wbean {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -62%) rotate(-6deg);
            font-size: 26px;
            background: rgba(255, 183, 3, 0.9);
            border: 2px solid #8d2219;
            border-radius: 50%;
            width: 42px;
            height: 42px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.45);
          }

          /* Login card */
          .login-banner {
            text-align: center;
            padding: 18px 14px 8px 14px;
          }
          .login-banner h1 {
            color: #FFB703;
            font-size: 38px;
            font-weight: 900;
            letter-spacing: 0.05em;
            margin-bottom: 4px;
          }
          .login-banner p {
            color: rgba(255, 248, 235, 0.8);
            font-size: 15px;
            margin: 0;
          }

          /* Make primary Streamlit Deal button punchy */
          div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #FFB703 0%, #FB8500 100%) !important;
            color: #1A1523 !important;
            font-weight: 900 !important;
            font-size: 16px !important;
            letter-spacing: 0.05em !important;
            border: 2px solid #FFF8EB !important;
            border-radius: 12px !important;
            padding: 0.65rem 1.1rem !important;
            box-shadow: 0 6px 18px rgba(251, 133, 0, 0.35) !important;
          }
          div.stButton > button[kind="primary"]:hover {
            filter: brightness(1.06);
            transform: translateY(-1px);
          }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _render_card_div(card_id: int, uris: Dict[int, str], extra_cls: str) -> str:
    c = CARDS_BY_ID[card_id]
    title = html.escape(c.title)
    return (
        f'<div class="lcard {extra_cls}" style="--accent:{c.accent};">'
        f'  <div class="art-box">'
        f'    <span class="cnum">{c.id:02d}</span>'
        f'    <img src="{uris[card_id]}" alt="{title}" />'
        f'  </div>'
        f'  <div class="ctitle">{title}</div>'
        f'</div>'
    )


def render_caller_stack_html(snap: Dict[str, Any], uris: Dict[int, str]) -> str:
    dealt: List[int] = snap["dealt_ids"]
    hardcore: bool = snap["hardcore_mode"]
    total: int = snap["total_cards"]
    status: str = snap["status"]

    mode_badge = (
        '<span class="h-pill hardcore">🔥 HARDCORE</span>'
        if hardcore
        else '<span class="h-pill casual">✨ CASUAL</span>'
    )

    timer_html = ""
    if snap["auto_deal"] and status == "playing":
        timer_html = (
            f'<span class="h-pill gold">⏱️ CHAOS {snap["auto_interval"]:.0f}s '
            f'({snap["time_to_next"]:.1f}s)</span>'
        )

    header = (
        f'<div class="stage-meta">'
        f'  <span>🃏 CARD {len(dealt)} / {total}</span>'
        f'  <span>{timer_html} {mode_badge}</span>'
        f'</div>'
    )

    if status == "lobby" or not dealt:
        # Preview fan of 3 iconic cards while waiting in lobby
        fan = (
            _render_card_div(25, uris, "prev-2")
            + _render_card_div(31, uris, "prev-1")
            + _render_card_div(1, uris, "top-card")
        )
        return (
            f'<div class="caller-stage">'
            f'  {header}'
            f'  <div class="card-stack-wrap">{fan}</div>'
            f'  <div class="prev-strip">Waiting for the Host to start Round {snap["round_id"] + 1}…</div>'
            f'</div>'
        )

    top_id = dealt[-1]
    layers = []
    prev_chips = ""

    if not hardcore and len(dealt) >= 2:
        if len(dealt) >= 3:
            layers.append(_render_card_div(dealt[-3], uris, "prev-2"))
        layers.append(_render_card_div(dealt[-2], uris, "prev-1"))
        layers.append(_render_card_div(top_id, uris, "top-card"))

        recent = dealt[-3:-1][::-1]  # most recent previous first
        chips = "".join(
            f'<span class="prev-chip">#{cid:02d} {html.escape(CARDS_BY_ID[cid].title)}</span>'
            for cid in recent
        )
        prev_chips = f'<div class="prev-strip">Previous: {chips}</div>'
    else:
        layers.append(_render_card_div(top_id, uris, "top-card solo"))
        if hardcore:
            prev_chips = '<div class="prev-strip" style="color:#FF8FA3;">No previous card peek — stay locked in!</div>'
        else:
            prev_chips = '<div class="prev-strip">First card of the round!</div>'

    extra_note = ""
    if status == "deck_empty":
        extra_note = (
            '<div class="prev-strip" style="color:#FFD166;margin-top:6px;">'
            '🏁 ALL 36 CARDS DEALT! Check your board and hit ¡LOTERÍA!</div>'
        )

    return (
        f'<div class="caller-stage">'
        f'  {header}'
        f'  <div class="card-stack-wrap">{"".join(layers)}</div>'
        f'  {prev_chips}'
        f'  {extra_note}'
        f'</div>'
    )


def render_login_screen(room: LoteriaRoom, uris: Dict[int, str]) -> None:
    st.markdown(
        """
        <div class="login-banner">
          <h1>🎴 TEAM LOTERÍA 2026</h1>
          <p>RPA • AI Agents • Data &amp; BI • Colombia 🇨🇴 • Mexico 🇲🇽 • Guatemala 🇬🇹 • USA 🇺🇸</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_l, col_mid, col_r = st.columns([1, 1.35, 1])
    with col_mid:
        with st.form("login_form", clear_on_submit=False):
            st.subheader("Join the Table")
            passcode = st.text_input(
                "Team Passcode",
                type="password",
                placeholder="Ask the Host on MS Teams",
            )
            display_name = st.text_input(
                "Nickname",
                max_chars=24,
                placeholder="e.g., El Jefe, Intern, Data Wizard, Tinto Boss...",
                help="Refreshing mid-game? Enter the exact same nickname to recover your board and beans!",
            )
            bean_label = st.selectbox("Choose Your Bean Marker", list(BEAN_OPTIONS.keys()))
            host_pin_input = st.text_input(
                "Host / Caller PIN (optional)",
                type="password",
                placeholder="Leave blank if you're playing normally",
            )
            submitted = st.form_submit_button(
                "🚀 Enter Game Room",
                type="primary",
                use_container_width=True,
            )

            if submitted:
                if passcode.strip() != TEAM_PASSCODE:
                    st.error("Wrong Team Passcode! Double-check with your Host on Teams.")
                elif not display_name.strip():
                    st.error("Please enter a nickname so everyone knows who yelled ¡LOTERÍA!")
                else:
                    is_host = host_pin_input.strip() == HOST_PIN
                    if host_pin_input.strip() and not is_host:
                        st.warning("Host PIN didn't match — joining as a regular player!")

                    bean_emoji = BEAN_OPTIONS[bean_label]
                    player = room.register_or_reconnect_player(display_name, bean_emoji)
                    st.session_state["authed"] = True
                    st.session_state["player_name"] = player.name
                    st.session_state["bean"] = player.bean
                    st.session_state["is_host"] = is_host
                    st.session_state["caller_only"] = False
                    snap = room.snapshot(player.name)
                    st.session_state["last_seen_round"] = snap["round_id"]
                    st.session_state["last_seen_status"] = snap["status"]
                    st.rerun()

        st.caption(
            "🏆 **Rule:** Fill your entire 4×4 board (**all 16 cards**) manually to win! "
            "No auto-daubing — if you laugh on Teams and miss a card, that's on you!"
        )

    # Fun little 6-card art teaser strip below login
    teaser_ids = [1, 2, 25, 26, 31, 13]
    tcols = st.columns(len(teaser_ids))
    for col, cid in zip(tcols, teaser_ids):
        c = CARDS_BY_ID[cid]
        with col:
            st.markdown(
                f'<div style="background:#FFF8EB;border:2px solid {c.accent};border-radius:10px;padding:5px;text-align:center;">'
                f'  <img src="{uris[cid]}" style="width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:6px;display:block;"/>'
                f'  <div style="font-size:11px;font-weight:900;color:#1A1523;text-transform:uppercase;margin-top:4px;">{html.escape(c.title)}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )


def render_sidebar(room: LoteriaRoom, snap: Dict[str, Any], player_name: str) -> None:
    with st.sidebar:
        st.markdown(f"### 👋 {player_name} {st.session_state.get('bean', '🫘')}")

        # Switch bean icon anytime
        bean_keys = list(BEAN_OPTIONS.keys())
        cur_bean = st.session_state.get("bean", "🫘")
        cur_idx = next((i for i, k in enumerate(bean_keys) if BEAN_OPTIONS[k] == cur_bean), 0)
        new_bean_label = st.selectbox("Bean Icon", bean_keys, index=cur_idx, key="sidebar_bean")
        if BEAN_OPTIONS[new_bean_label] != cur_bean:
            st.session_state["bean"] = BEAN_OPTIONS[new_bean_label]
            room.update_player_bean(player_name, BEAN_OPTIONS[new_bean_label])
            st.rerun()

        st.divider()
        st.markdown(f"### 🏆 Table ({len(snap['players'])} Players)")
        for p in snap["players"]:
            dot = "🟢" if p["active"] else "⚪"
            you = " *(you)*" if p["name"].lower() == player_name.lower() else ""
            false_txt = f" · 💀{p['false_calls']}" if p["false_calls"] else ""
            st.markdown(
                f"{dot} **{p['bean']} {p['name']}**{you}  \n"
                f"<span style='font-size:12px;opacity:0.8;'>"
                f"🏆 {p['wins']} wins · 🫘 {p['marked_count']}/16{false_txt}"
                f"</span>",
                unsafe_allow_html=True,
            )

        st.divider()

        # Host PIN unlock / lock
        if not st.session_state.get("is_host", False):
            with st.expander("🎙️ Become Host / Caller"):
                pin = st.text_input("Enter Host PIN", type="password", key="unlock_pin")
                if st.button("Unlock Caller Controls", use_container_width=True):
                    if pin.strip() == HOST_PIN:
                        st.session_state["is_host"] = True
                        st.rerun()
                    else:
                        st.error("Incorrect Host PIN.")
        else:
            st.success("🎙️ Host Controls Active")
            caller_only = st.checkbox(
                "Caller-Only View (hide my board for Teams screen-share)",
                value=st.session_state.get("caller_only", False),
                key="caller_only_chk",
            )
            if caller_only != st.session_state.get("caller_only", False):
                st.session_state["caller_only"] = caller_only
                st.rerun()

            with st.expander("⚙️ Room Admin"):
                other_names = [
                    p["name"]
                    for p in snap["players"]
                    if p["name"].lower() != player_name.lower()
                ]
                if other_names:
                    kick_target = st.selectbox("Remove inactive player", other_names, key="kick_sel")
                    if st.button("Remove Player", use_container_width=True):
                        room.remove_player(kick_target)
                        st.rerun()
                if st.button("🏠 Return All to Lobby", use_container_width=True):
                    room.return_to_lobby()
                    st.rerun()
                if st.button("🧹 Reset Session Wins", use_container_width=True):
                    room.reset_all_scores()
                    st.rerun()

        st.divider()
        if st.button("🚪 Leave Table", use_container_width=True):
            for k in ["authed", "player_name", "bean", "is_host", "caller_only"]:
                st.session_state.pop(k, None)
            st.rerun()


def render_victory_screen(room: LoteriaRoom, snap: Dict[str, Any], uris: Dict[int, str], is_host: bool) -> None:
    winner = html.escape(snap["winner_name"] or "Winner")
    draws = len(snap["dealt_ids"])

    if st.session_state.get("celebrated_round") != snap["round_id"]:
        st.session_state["celebrated_round"] = snap["round_id"]
        st.balloons()

    st.markdown(
        f"""
        <div class="win-hero">
          <h1>🎉 ¡LOTERÍA! {winner.upper()} WINS! 🎉</h1>
          <p>Full 16/16 Tabla completed in {draws} of {snap['total_cards']} cards!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c_left, c_right = st.columns([1.35, 1])
    with c_left:
        st.markdown("#### 🎴 Verified Winning Tabla")
        tiles_html = []
        wbean = snap["winner_bean"]
        for cid in snap["winner_board"]:
            card = CARDS_BY_ID[cid]
            tiles_html.append(
                f'<div class="win-tile" style="--accent:{card.accent};">'
                f'  <img src="{uris[cid]}" alt="{html.escape(card.title)}" />'
                f'  <div class="wbean">{wbean}</div>'
                f'  <div class="wt">{html.escape(card.title)}</div>'
                f'</div>'
            )
        st.markdown(f'<div class="win-grid">{"".join(tiles_html)}</div>', unsafe_allow_html=True)

    with c_right:
        st.markdown("#### 🏆 Session Scoreboard")
        for idx, p in enumerate(snap["players"], start=1):
            medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(idx, f"#{idx}")
            false_txt = f" · 💀 {p['false_calls']} false" if p["false_calls"] else ""
            st.markdown(
                f"**{medal} {p['bean']} {p['name']}** — **{p['wins']}** win{'s' if p['wins'] != 1 else ''}{false_txt}"
            )

        st.divider()
        if is_host:
            hc = st.toggle(
                "🔥 Hardcore Mode (top card only, no 2-card sliver)",
                value=snap["hardcore_mode"],
                key="win_hc_toggle",
            )
            if hc != snap["hardcore_mode"]:
                room.set_hardcore_mode(hc)

            if st.button("🔄 Deal Next Round (Fresh Random Boards)", type="primary", use_container_width=True):
                room.start_new_round(reshuffle_boards=True)
                st.rerun()
        else:
            st.info("⏳ Waiting for the Host to shuffle and deal the next round…")


def main() -> None:
    inject_global_css()
    room = get_room()
    uris = get_card_uris(get_deck_fingerprint())

    if not st.session_state.get("authed"):
        render_login_screen(room, uris)
        return

    player_name: str = st.session_state["player_name"]
    is_host: bool = bool(st.session_state.get("is_host", False))
    caller_only: bool = is_host and bool(st.session_state.get("caller_only", False))

    # Ensure player exists after any server restart
    room.register_or_reconnect_player(player_name, st.session_state.get("bean", "🫘"))
    room.tick()
    snap = room.snapshot(player_name)

    st.session_state["last_seen_round"] = snap["round_id"]
    st.session_state["last_seen_status"] = snap["status"]

    render_sidebar(room, snap, player_name)

    # Compact fiesta top bar
    mode_chip = (
        '<span class="h-pill hardcore">🔥 HARDCORE</span>'
        if snap["hardcore_mode"]
        else '<span class="h-pill casual">✨ CASUAL</span>'
    )
    round_label = f"ROUND {snap['round_id']}" if snap["round_id"] > 0 else "LOBBY"
    st.markdown(
        f"""
        <div class="loteria-hero">
          <div class="hero-brand">
            <div>
              <div class="hero-title">🎴 TEAM LOTERÍA 2026</div>
              <div class="hero-sub">Full Board (16/16) • Manual Beans • Voice-First on Teams</div>
            </div>
          </div>
          <div class="hero-badges">
            <span class="h-pill gold">{round_label}</span>
            {mode_chip}
            <span class="h-pill">👥 {len(snap['players'])} Players</span>
            <span class="h-pill">{st.session_state.get('bean', '🫘')} {html.escape(player_name)}</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- VICTORY SCREEN (auto-polls every 2s so players auto-jump when Host deals next round) ---
    if snap["status"] == "won":
        @st.fragment(run_every=2.0)
        def _won_watcher() -> None:
            room.touch_player(player_name)
            live = room.snapshot(player_name)
            if live["status"] != "won" or live["round_id"] != st.session_state.get("last_seen_round"):
                st.rerun(scope="app")

        render_victory_screen(room, snap, uris, is_host)
        _won_watcher()
        return

    # --- MAIN TABLETOP: CALLER STAGE (LEFT) + 4x4 TABLA (RIGHT) ---
    poll_sec = 0.85 if snap["status"] == "playing" else 2.0

    @st.fragment(run_every=poll_sec)
    def caller_stage_fragment() -> None:
        room.touch_player(player_name)
        room.tick()
        live = room.snapshot(player_name)

        # Full-app rerun ONLY when round or phase transitions (Lobby -> Playing -> Won)
        if (
            live["round_id"] != st.session_state.get("last_seen_round")
            or live["status"] != st.session_state.get("last_seen_status")
        ):
            st.session_state["last_seen_round"] = live["round_id"]
            st.session_state["last_seen_status"] = live["status"]
            st.rerun(scope="app")

        # Live False Lotería roast banner
        alert = live.get("alert")
        if alert and alert["kind"] == "false_loteria":
            st.markdown(
                f"""
                <div class="roast-banner">
                  <div class="roast-title">{html.escape(alert['title'])}</div>
                  <div class="roast-detail">{html.escape(alert['detail'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Visual card deck stack (with 2-card sliver in Casual or single top card in Hardcore)
        st.markdown(render_caller_stack_html(live, uris), unsafe_allow_html=True)

        # Host / Caller Control Deck (fast fragment-local clicks!)
        if is_host:
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            if live["status"] == "lobby":
                hc_toggle = st.toggle(
                    "🔥 Hardcore Mode (hide previous 2 card slivers)",
                    value=live["hardcore_mode"],
                    key="lobby_hc_toggle",
                )
                if hc_toggle != live["hardcore_mode"]:
                    room.set_hardcore_mode(hc_toggle)
                    st.rerun(scope="app")

                if st.button("🚀 START ROUND & DEAL BOARDS", type="primary", use_container_width=True):
                    room.start_new_round(reshuffle_boards=True)
                    st.rerun(scope="app")

            elif live["status"] in ("playing", "deck_empty"):
                # Rapid-fire manual deal button
                if live["status"] == "playing":
                    if st.button(
                        f"⚡ DEAL NEXT CARD  ({live['remaining_cards']} left)",
                        type="primary",
                        use_container_width=True,
                        key="deal_next_btn",
                    ):
                        room.deal_next_card()
                        st.rerun(scope="fragment")

                    # Optional Host Caller Cue (Dicho)
                    if live["dealt_ids"]:
                        top_card = CARDS_BY_ID[live["dealt_ids"][-1]]
                        st.markdown(
                            f'<div class="dicho-box">🎙️ <b>{html.escape(top_card.title)}:</b> '
                            f'{html.escape(top_card.dicho)}</div>',
                            unsafe_allow_html=True,
                        )

                    # Chaos Auto-Timer Controls
                    t_c1, t_c2 = st.columns([1.25, 1])
                    speed_labels = list(AUTO_SPEED_OPTIONS.keys())
                    cur_speed_idx = next(
                        (i for i, k in enumerate(speed_labels) if abs(AUTO_SPEED_OPTIONS[k] - live["auto_interval"]) < 0.2),
                        1,
                    )
                    with t_c1:
                        chosen_speed = st.selectbox(
                            "Chaos Speed",
                            speed_labels,
                            index=cur_speed_idx,
                            label_visibility="collapsed",
                            key="chaos_speed_sel",
                        )
                        new_interval = AUTO_SPEED_OPTIONS[chosen_speed]
                        if abs(new_interval - live["auto_interval"]) > 0.1:
                            room.set_auto_deal(live["auto_deal"], new_interval)
                    with t_c2:
                        if live["auto_deal"]:
                            if st.button("⏸️ Pause", use_container_width=True, key="pause_timer_btn"):
                                room.set_auto_deal(False)
                                st.rerun(scope="fragment")
                        else:
                            if st.button("⏱️ Chaos Auto", use_container_width=True, key="start_timer_btn"):
                                room.set_auto_deal(True, new_interval)
                                st.rerun(scope="fragment")

                # Quick Casual/Hardcore switch + Reshuffle
                m_c1, m_c2 = st.columns([1.2, 1])
                with m_c1:
                    hc_live = st.toggle(
                        "🔥 Hardcore",
                        value=live["hardcore_mode"],
                        key="live_hc_toggle",
                    )
                    if hc_live != live["hardcore_mode"]:
                        room.set_hardcore_mode(hc_live)
                        st.rerun(scope="app")
                with m_c2:
                    if st.button("🔄 New Round", use_container_width=True, key="reshuffle_btn"):
                        room.start_new_round(reshuffle_boards=True)
                        st.rerun(scope="app")

        # Live bean-progress pulse chips (so everyone feels the 15/16 suspense!)
        if live["status"] in ("playing", "deck_empty") and live["players"]:
            chips = []
            for p in live["players"]:
                hot = "border-color:#FFB703;color:#FFD166;" if p["marked_count"] >= 14 else ""
                chips.append(
                    f'<span class="prev-chip" style="{hot}">'
                    f'{p["bean"]} {html.escape(p["name"])}: {p["marked_count"]}/16</span>'
                )
            st.markdown(
                f'<div style="margin-top:10px;text-align:center;">{"".join(chips)}</div>',
                unsafe_allow_html=True,
            )

    @st.fragment
    def player_board_fragment() -> None:
        live = room.snapshot(player_name)
        me = live["me"]
        if not me or len(me["board"]) != 16:
            st.warning("Generating your tabla…")
            return

        board_cards = [
            {
                "id": cid,
                "title": CARDS_BY_ID[cid].title,
                "accent": CARDS_BY_ID[cid].accent,
                "img": uris[cid],
            }
            for cid in me["board"]
        ]

        can_claim = live["status"] in ("playing", "deck_empty")
        event = loteria_board(
            cards=board_cards,
            initial_marked=me["marked"],
            bean=st.session_state.get("bean", me["bean"]),
            round_id=live["round_id"],
            can_claim=can_claim,
            cooldown_sec=me["cooldown_remaining"],
            key=f"loteria_board_r{live['round_id']}",
        )

        if isinstance(event, dict):
            action = event.get("action")
            marked = event.get("marked", [])
            nonce = str(event.get("nonce", ""))
            if action == "sync":
                if nonce != st.session_state.get("last_sync_nonce"):
                    st.session_state["last_sync_nonce"] = nonce
                    room.sync_marks(player_name, marked)
            elif action == "loteria":
                if nonce != st.session_state.get("last_loteria_nonce"):
                    st.session_state["last_loteria_nonce"] = nonce
                    won, msg = room.claim_loteria(player_name, marked, nonce)
                    if won:
                        st.rerun(scope="app")
                    elif msg:
                        # Immediately display the roast & sync cooldown across fragments
                        st.rerun(scope="app")

    if caller_only:
        _, mid, _ = st.columns([0.5, 1.3, 0.5])
        with mid:
            caller_stage_fragment()
    else:
        col_caller, col_board = st.columns([0.82, 1.32], gap="medium")
        with col_caller:
            caller_stage_fragment()
        with col_board:
            player_board_fragment()

    # In lobby, show an optional collapsible gallery of all 36 cards so teammates can laugh before Round 1!
    if snap["status"] == "lobby":
        with st.expander("🎨 Preview All 36 Cards in the Deck", expanded=False):
            cols_per_row = 6
            for i in range(0, len(DECK), cols_per_row):
                row_cards = DECK[i : i + cols_per_row]
                rcols = st.columns(cols_per_row)
                for rcol, card in zip(rcols, row_cards):
                    with rcol:
                        st.markdown(
                            f'<div style="background:#FFF8EB;border:2px solid {card.accent};border-radius:8px;padding:4px;text-align:center;margin-bottom:8px;">'
                            f'  <img src="{uris[card.id]}" style="width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:5px;display:block;"/>'
                            f'  <div style="font-size:10px;font-weight:900;color:#1A1523;text-transform:uppercase;margin-top:3px;">#{card.id:02d} {html.escape(card.title)}</div>'
                            f'</div>',
                            unsafe_allow_html=True,
                        )


if __name__ == "__main__":
    main()
