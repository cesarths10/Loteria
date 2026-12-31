"""Card catalog and optimized image loader for Team Lotería."""

from __future__ import annotations

import base64
import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional


@dataclass(frozen=True)
class LoteriaCard:
    id: int
    slug: str
    title: str
    dicho: str
    category: str
    accent: str


ASSETS_DIR = Path(__file__).parent / "assets" / "cards"

DECK: List[LoteriaCard] = [
    # --- Dev, RPA & AI Agents (1-6) ---
    LoteriaCard(1, "01_the_developer", "The Developer", "Three monitors, five mugs, zero sleep.", "Dev & AI", "#2EC4B6"),
    LoteriaCard(2, "02_ai_agent", "AI Agent", "Confidently hallucinating at 100 tokens a second.", "Dev & AI", "#00B4D8"),
    LoteriaCard(3, "03_botzy", "Botzy", "Your cheeky neighborhood automation sidekick.", "Dev & AI", "#00BBF9"),
    LoteriaCard(4, "04_the_bug", "The Bug", "Not broken—it's an undocumented feature.", "Dev & AI", "#06D6A0"),
    LoteriaCard(5, "05_hacker", "Hacker", "Hoodie up, dark mode on, green terminal flying.", "Dev & AI", "#38B000"),
    LoteriaCard(6, "06_prod_fire", "Prod Fire", "Friday at 4:55 PM. Sipping coffee. Totally fine.", "Dev & AI", "#F77F00"),

    # --- Data Engineering, BI, Databases & Pop Culture (7-12) ---
    LoteriaCard(7, "07_bender", "Bender", "Shiny metal attitude, zero regard for SLAs.", "Pop Culture", "#8D99AE"),
    LoteriaCard(8, "08_the_database", "The Database", "No WHERE clause, pure unfiltered adrenaline.", "Data & BI", "#E9C46A"),
    LoteriaCard(9, "09_the_dashboard", "The Dashboard", "Thirty KPIs and they still ask for a CSV.", "Data & BI", "#00BBF9"),
    LoteriaCard(10, "10_the_spreadsheet", "The Spreadsheet", "Built a cloud lakehouse... exported right back to Excel.", "Data & BI", "#38B000"),
    LoteriaCard(11, "11_1_on_1", "1 on 1", "Calendar says 'Quick Catch-Up'... instant sweat.", "Office", "#E76F51"),
    LoteriaCard(12, "12_the_cloud", "The Cloud", "Someone else's computer with a spicy monthly bill.", "Data & BI", "#48CAE4"),

    # --- Remote Office, Pop Culture & Fiesta (13-18) ---
    LoteriaCard(13, "13_el_jefe", "El Jefe", "Quick 5-minute sync that lasts 45 minutes.", "Office", "#D62828"),
    LoteriaCard(14, "14_the_email", "The Email", "Per my last message, attached once again.", "Office", "#F77F00"),
    LoteriaCard(15, "15_digital_diva", "Digital Diva", "Ring light on max, serving main-stage Teams glam.", "Pop Culture", "#FF006E"),
    LoteriaCard(16, "16_pinata", "Piñata", "Whack the backlog until sweet release candy drops.", "Mexico", "#FF5D8F"),
    LoteriaCard(17, "17_el_chisme", "El Chisme", "Keep a straight face on camera, check the side chat.", "Office", "#FF006E"),
    LoteriaCard(18, "18_side_quest", "Side Quest", "Ignored the main ticket, built a whole new app.", "Office", "#06D6A0"),

    # --- Pop Culture, Internet & Mexico (19-24) ---
    LoteriaCard(19, "19_the_intern", "The Intern", "Week one and somehow already has admin rights.", "Pop Culture", "#FFB703"),
    LoteriaCard(20, "20_touch_grass", "Touch Grass", "Close VS Code, step outside, see the sun.", "Pop Culture", "#52B788"),
    LoteriaCard(21, "21_luchador", "Luchador", "Off the top rope straight into a P1 hotfix.", "Mexico", "#E63946"),
    LoteriaCard(22, "22_the_wifi", "The Wi-Fi", "Frozen mid-sentence with the worst possible face.", "Pop Culture", "#0096C7"),
    LoteriaCard(23, "23_brain_rot", "Brain Rot", "One quick five-minute scroll turned into 2 AM.", "Pop Culture", "#F15BB5"),
    LoteriaCard(24, "24_the_burnout", "The Burnout", "Candle burning at both ends, dreaming of PTO.", "Pop Culture", "#E63946"),

    # --- Colombia & Mexico Flavor (25-30) ---
    LoteriaCard(25, "25_tinto", "Tinto", "Colombian rocket fuel at 7 AM and 3 PM.", "Colombia", "#BC4749"),
    LoteriaCard(26, "26_the_arepa", "The Arepa", "Crispy outside, melty cheese inside, undefeated.", "Colombia", "#FFB703"),
    LoteriaCard(27, "27_axolotl", "Axolotl", "Unbothered pink water dragon smiling through chaos.", "Mexico", "#FF758F"),
    LoteriaCard(28, "28_the_empanada", "The Empanada", "Golden crunch with extra ají on top.", "Colombia", "#FB8500"),
    LoteriaCard(29, "29_mariachi", "Mariachi", "Trumpets, strings, and instant fiesta energy.", "Mexico", "#D62828"),
    LoteriaCard(30, "30_bandeja_paisa", "Bandeja Paisa", "Guaranteed 2 PM food coma on camera.", "Colombia", "#E76F51"),

    # --- Guatemala, Mexico & USA Flavor (31-36) ---
    LoteriaCard(31, "31_quetzal", "Quetzal", "Rare, majestic, and emerald green like a passing build.", "Guatemala", "#00A878"),
    LoteriaCard(32, "32_the_volcano", "The Volcano", "Antigua twilight views, fiery and unforgettable.", "Guatemala", "#D62828"),
    LoteriaCard(33, "33_elote", "Elote", "Mayo, cotija, lime, and chili powder on a stick.", "Mexico", "#FFB703"),
    LoteriaCard(34, "34_torta", "Torta", "Toasted bolillo stacked taller than the sprint backlog.", "Mexico", "#F77F00"),
    LoteriaCard(35, "35_iced_coffee", "Iced Coffee", "Twenty degrees outside, still ordering it iced.", "USA", "#FF758F"),
    LoteriaCard(36, "36_pyramid", "Pyramid", "Ancient Mesoamerican steps glowing gold at sunset.", "Mexico", "#E9C46A"),
]

CARDS_BY_ID: Dict[int, LoteriaCard] = {card.id: card for card in DECK}


def _fallback_svg_data_uri(card: LoteriaCard) -> str:
    """Clean placeholder SVG if an image asset is missing during dev."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 480">'
        f'<rect width="360" height="480" fill="{card.accent}"/>'
        f'<circle cx="180" cy="220" r="95" fill="rgba(255,255,255,0.22)"/>'
        f'<text x="180" y="240" text-anchor="middle" font-family="Georgia,serif" '
        f'font-size="72" font-weight="bold" fill="#FFF8EB">{card.id:02d}</text>'
        f'</svg>'
    )
    encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def _resolve_card_asset(slug: str) -> Optional[Path]:
    for ext in ("webp", "png", "svg"):
        p = ASSETS_DIR / f"{slug}.{ext}"
        if p.exists():
            return p
    return None


def get_deck_fingerprint() -> str:
    """Fast cache-busting signature so Streamlit Cloud reloads art whenever cards change."""
    h = hashlib.sha256()
    for card in DECK:
        asset = _resolve_card_asset(card.slug)
        if asset is not None:
            st_info = asset.stat()
            h.update(f"{card.id}:{card.slug}:{asset.name}:{st_info.st_size}:{int(st_info.st_mtime)}|".encode())
        else:
            h.update(f"{card.id}:{card.slug}:missing|".encode())
    return h.hexdigest()[:16]


def load_all_card_data_uris() -> Dict[int, str]:
    """Load all 36 compressed cards into memory as data URIs."""
    uris: Dict[int, str] = {}
    for card in DECK:
        asset = _resolve_card_asset(card.slug)
        if asset is None:
            uris[card.id] = _fallback_svg_data_uri(card)
            continue
        raw = asset.read_bytes()
        ext = asset.suffix.lower()
        if ext == ".webp":
            mime = "image/webp"
        elif ext == ".png":
            mime = "image/png"
        else:
            mime = "image/svg+xml"
        uris[card.id] = f"data:{mime};base64," + base64.b64encode(raw).decode("ascii")
    return uris
