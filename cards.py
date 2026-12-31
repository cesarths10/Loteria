"""Card catalog and optimized image loader for Team Lotería."""

from __future__ import annotations

import base64
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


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
    LoteriaCard(3, "03_the_bot", "The Bot", "One pixel moved and the whole RPA run cried.", "Dev & AI", "#FF6B6B"),
    LoteriaCard(4, "04_the_bug", "The Bug", "Not broken—it's an undocumented feature.", "Dev & AI", "#06D6A0"),
    LoteriaCard(5, "05_the_prompt", "The Prompt", "Please act as a senior engineer and don't break prod.", "Dev & AI", "#9B5DE5"),
    LoteriaCard(6, "06_prod_fire", "Prod Fire", "Friday at 4:55 PM. Sipping coffee. Totally fine.", "Dev & AI", "#F77F00"),

    # --- Data Engineering, BI, Databases & ETL (7-12) ---
    LoteriaCard(7, "07_the_pipeline", "The Pipeline", "Leaking JSON right before the morning refresh.", "Data & BI", "#2A9D8F"),
    LoteriaCard(8, "08_the_database", "The Database", "No WHERE clause, pure unfiltered adrenaline.", "Data & BI", "#E9C46A"),
    LoteriaCard(9, "09_the_dashboard", "The Dashboard", "Thirty KPIs and they still ask for a CSV.", "Data & BI", "#00BBF9"),
    LoteriaCard(10, "10_the_spreadsheet", "The Spreadsheet", "Built a cloud lakehouse... exported right back to Excel.", "Data & BI", "#38B000"),
    LoteriaCard(11, "11_the_schema", "The Schema", "Why does this foreign key point to itself?!", "Data & BI", "#E76F51"),
    LoteriaCard(12, "12_the_cloud", "The Cloud", "Someone else's computer with a spicy monthly bill.", "Data & BI", "#48CAE4"),

    # --- Remote Office, Millennial & Gen Z Corporate (13-18) ---
    LoteriaCard(13, "13_el_jefe", "El Jefe", "Quick 5-minute sync that lasts 45 minutes.", "Office", "#D62828"),
    LoteriaCard(14, "14_the_email", "The Email", "Per my last message, attached once again.", "Office", "#F77F00"),
    LoteriaCard(15, "15_on_mute", "On Mute", "Oscar-worthy monologue... nobody heard a word.", "Office", "#EF476F"),
    LoteriaCard(16, "16_the_meeting", "The Meeting", "This definitely could have been a Teams message.", "Office", "#8338EC"),
    LoteriaCard(17, "17_el_chisme", "El Chisme", "Keep a straight face on camera, check the side chat.", "Office", "#FF006E"),
    LoteriaCard(18, "18_side_quest", "Side Quest", "Ignored the main ticket, built a whole new app.", "Office", "#06D6A0"),

    # --- Pop Culture & Internet Humor (19-24) ---
    LoteriaCard(19, "19_the_intern", "The Intern", "Week one and somehow already has admin rights.", "Pop Culture", "#FFB703"),
    LoteriaCard(20, "20_touch_grass", "Touch Grass", "Close VS Code, step outside, see the sun.", "Pop Culture", "#52B788"),
    LoteriaCard(21, "21_main_character", "Main Character", "Entering standup with iced coffee and zero stress.", "Pop Culture", "#FF5D8F"),
    LoteriaCard(22, "22_the_wifi", "The Wi-Fi", "Frozen mid-sentence with the worst possible face.", "Pop Culture", "#0096C7"),
    LoteriaCard(23, "23_brain_rot", "Brain Rot", "One quick five-minute scroll turned into 2 AM.", "Pop Culture", "#F15BB5"),
    LoteriaCard(24, "24_the_burnout", "The Burnout", "Candle burning at both ends, dreaming of PTO.", "Pop Culture", "#E63946"),

    # --- Colombia Flavor (25-30) ---
    LoteriaCard(25, "25_tinto", "Tinto", "Colombian rocket fuel at 7 AM and 3 PM.", "Colombia", "#BC4749"),
    LoteriaCard(26, "26_the_arepa", "The Arepa", "Crispy outside, melty cheese inside, undefeated.", "Colombia", "#FFB703"),
    LoteriaCard(27, "27_chiguiro", "Chigüiro", "Zero panic during a P1 outage. Pure zen.", "Colombia", "#2A9D8F"),
    LoteriaCard(28, "28_the_empanada", "The Empanada", "Golden crunch with extra ají on top.", "Colombia", "#FB8500"),
    LoteriaCard(29, "29_el_sombrero", "El Sombrero", "Instant party mode, Vallenato turned up to eleven.", "Colombia", "#219EBC"),
    LoteriaCard(30, "30_bandeja_paisa", "Bandeja Paisa", "Guaranteed 2 PM food coma on camera.", "Colombia", "#E76F51"),

    # --- Guatemala & USA Flavor (31-36) ---
    LoteriaCard(31, "31_quetzal", "Quetzal", "Rare, majestic, and emerald green like a passing build.", "Guatemala", "#00A878"),
    LoteriaCard(32, "32_the_volcano", "The Volcano", "Antigua twilight views, fiery and unforgettable.", "Guatemala", "#D62828"),
    LoteriaCard(33, "33_chicken_bus", "Chicken Bus", "Faster than fiber internet through the mountains.", "Guatemala", "#F77F00"),
    LoteriaCard(34, "34_the_tamal", "The Tamal", "Holiday legend wrapped in green, worth every bite.", "Guatemala", "#9E2A2B"),
    LoteriaCard(35, "35_iced_coffee", "Iced Coffee", "Twenty degrees outside, still ordering it iced.", "USA", "#FF758F"),
    LoteriaCard(36, "36_road_trip", "Road Trip", "Out of Office responder ON, sunset highway ahead.", "USA", "#9B5DE5"),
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


def load_all_card_data_uris() -> Dict[int, str]:
    """Load all 36 compressed WebP cards into memory as data URIs."""
    uris: Dict[int, str] = {}
    for card in DECK:
        webp_path = ASSETS_DIR / f"{card.slug}.webp"
        png_path = ASSETS_DIR / f"{card.slug}.png"
        svg_path = ASSETS_DIR / f"{card.slug}.svg"
        if webp_path.exists():
            raw = webp_path.read_bytes()
            uris[card.id] = "data:image/webp;base64," + base64.b64encode(raw).decode("ascii")
        elif png_path.exists():
            raw = png_path.read_bytes()
            uris[card.id] = "data:image/png;base64," + base64.b64encode(raw).decode("ascii")
        elif svg_path.exists():
            raw = svg_path.read_bytes()
            uris[card.id] = "data:image/svg+xml;base64," + base64.b64encode(raw).decode("ascii")
        else:
            uris[card.id] = _fallback_svg_data_uri(card)
    return uris
