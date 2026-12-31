"""Generate matching retro-screenprint SVG Lotería illustrations for cards without WebP art yet.

Every SVG uses the exact same bold ink outlines, warm vintage starbursts,
halftone textures, and marigold/turquoise/terracotta/crimson/emerald palette
as the Nano Banana cards. Whenever a WebP is added for any slug, cards.py
automatically prefers the .webp over the .svg!
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Dict

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "cards"
INK = "#1B1624"
CREAM = "#FFF4DC"


def _sunburst(cx: float, cy: float, r: float, color: str, rays: int = 16) -> str:
    parts = []
    step = 360.0 / rays
    for i in range(rays):
        a1 = math.radians(i * step)
        a2 = math.radians(i * step + step * 0.48)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        parts.append(f'<polygon points="{cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="{color}" opacity="0.32"/>')
    return "".join(parts)


def _sparkles(points) -> str:
    out = []
    for x, y, s, c in points:
        out.append(
            f'<path d="M{x},{y-s} Q{x},{y} {x+s},{y} Q{x},{y} {x},{y+s} '
            f'Q{x},{y} {x-s},{y} Q{x},{y} {x},{y-s} Z" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        )
    return "".join(out)


def _wrap(bg1: str, bg2: str, ray_color: str, body: str, uid: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 480">
  <defs>
    <linearGradient id="bg_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <pattern id="dots_{uid}" width="12" height="12" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="1.4" fill="#1B1624" opacity="0.09"/>
    </pattern>
  </defs>
  <rect width="360" height="480" fill="url(#bg_{uid})"/>
  {_sunburst(180, 225, 340, ray_color, 18)}
  <rect width="360" height="480" fill="url(#dots_{uid})"/>
  {body}
</svg>'''


def build_svgs() -> Dict[str, str]:
    cards: Dict[str, str] = {}

    # 03_the_bot: Stressed RPA robot with 4 frantic arms + spinning gears + flowchart arrows
    cards["03_the_bot"] = _wrap("#F06543", "#F4A261", "#FFE66D", f'''
      <path d="M35,115 C90,75 270,75 325,115" fill="none" stroke="#00B4D8" stroke-width="8" stroke-dasharray="14 8" stroke-linecap="round"/>
      <polygon points="328,116 308,98 312,126" fill="#00B4D8" stroke="{INK}" stroke-width="3"/>
      <!-- Frantic arms -->
      <path d="M115,240 C55,210 45,155 72,135" fill="none" stroke="#90E0EF" stroke-width="18" stroke-linecap="round"/>
      <path d="M115,240 C55,210 45,155 72,135" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M245,240 C305,210 315,155 288,135" fill="none" stroke="#90E0EF" stroke-width="18" stroke-linecap="round"/>
      <path d="M245,240 C305,210 315,155 288,135" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M115,295 C55,315 58,365 95,380" fill="none" stroke="#48CAE4" stroke-width="16" stroke-linecap="round"/>
      <path d="M245,295 C305,315 302,365 265,380" fill="none" stroke="#48CAE4" stroke-width="16" stroke-linecap="round"/>
      <!-- Antenna -->
      <line x1="180" y1="88" x2="180" y2="128" stroke="{INK}" stroke-width="7"/>
      <circle cx="180" cy="78" r="14" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <!-- Robot Head -->
      <rect x="108" y="122" width="144" height="106" rx="22" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="124" y="138" width="112" height="58" rx="12" fill="#1D3557" stroke="{INK}" stroke-width="4"/>
      <!-- Spiral stressed eyes -->
      <circle cx="154" cy="167" r="16" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <circle cx="154" cy="167" r="7" fill="{INK}"/>
      <circle cx="206" cy="167" r="16" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <circle cx="206" cy="167" r="7" fill="{INK}"/>
      <!-- Zigzag mouth -->
      <polyline points="142,211 154,203 166,214 178,203 190,214 202,203 216,211" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Sweat drops -->
      <path d="M268,128 Q284,152 268,162 Q252,152 268,128 Z" fill="#48CAE4" stroke="{INK}" stroke-width="4"/>
      <path d="M88,150 Q100,168 88,176 Q76,168 88,150 Z" fill="#48CAE4" stroke="{INK}" stroke-width="4"/>
      <!-- Body -->
      <rect x="116" y="236" width="128" height="114" rx="18" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <rect x="138" y="256" width="84" height="52" rx="8" fill="#FFF4DC" stroke="{INK}" stroke-width="4"/>
      <!-- Spinning wheel on chest -->
      <circle cx="180" cy="282" r="16" fill="none" stroke="#E63946" stroke-width="6" stroke-dasharray="28 16"/>
      <!-- Desk + keyboard + mouse -->
      <rect x="46" y="366" width="268" height="72" rx="14" fill="#6D4C3D" stroke="{INK}" stroke-width="6"/>
      <rect x="78" y="382" width="154" height="36" rx="7" fill="#E9ECEF" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="268" cy="400" rx="22" ry="15" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(56,82,13,"#FFF4DC"),(308,290,15,"#FFE66D")])}
    ''', "03")

    # 04_the_bug: Smug neon-emerald beetle in sunglasses lounging in swivel chair
    cards["04_the_bug"] = _wrap("#1D2D50", "#3D1E3A", "#E63946", f'''
      <!-- Circuit lines -->
      <g stroke="#FFB703" stroke-width="4" fill="none" opacity="0.6">
        <polyline points="20,90 80,90 105,115"/>
        <polyline points="340,100 280,100 255,125"/>
        <polyline points="30,360 95,360 120,335"/>
        <polyline points="330,350 265,350 240,325"/>
      </g>
      <!-- Flashing sirens -->
      <path d="M44,82 A20,20 0 0,1 84,82 Z" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <path d="M276,82 A20,20 0 0,1 316,82 Z" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <!-- Swivel chair back -->
      <rect x="92" y="130" width="176" height="225" rx="34" fill="#9E2A2B" stroke="{INK}" stroke-width="6"/>
      <rect x="110" y="150" width="140" height="182" rx="24" fill="#BC4749" stroke="{INK}" stroke-width="4"/>
      <!-- Chair stand -->
      <rect x="170" y="360" width="20" height="65" fill="#495057" stroke="{INK}" stroke-width="5"/>
      <line x1="115" y1="425" x2="245" y2="425" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
      <!-- Beetle body -->
      <ellipse cx="180" cy="272" rx="76" ry="96" fill="#06D6A0" stroke="{INK}" stroke-width="6"/>
      <line x1="180" y1="210" x2="180" y2="368" stroke="{INK}" stroke-width="5"/>
      <circle cx="145" cy="262" r="14" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <circle cx="215" cy="262" r="14" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <circle cx="152" cy="316" r="11" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <circle cx="208" cy="316" r="11" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <!-- Beetle head -->
      <ellipse cx="180" cy="176" rx="54" ry="42" fill="#05B384" stroke="{INK}" stroke-width="6"/>
      <!-- Antennae -->
      <path d="M150,140 C130,100 105,100 96,116" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <path d="M210,140 C230,100 255,100 264,116" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <!-- Cool sunglasses -->
      <rect x="132" y="156" width="42" height="24" rx="6" fill="#141414" stroke="{CREAM}" stroke-width="3"/>
      <rect x="186" y="156" width="42" height="24" rx="6" fill="#141414" stroke="{CREAM}" stroke-width="3"/>
      <line x1="174" y1="166" x2="186" y2="166" stroke="{CREAM}" stroke-width="4"/>
      <!-- Smug grin -->
      <path d="M156,196 Q180,210 206,194" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>
      <!-- Legs casually kicked up -->
      <path d="M108,248 Q64,230 56,260" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <path d="M252,248 Q296,230 304,260" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <path d="M108,305 Q64,312 60,342" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <path d="M252,305 Q296,312 300,342" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      {_sparkles([(56,162,13,"#FFB703"),(304,172,14,"#06D6A0")])}
    ''', "04")

    # 05_the_prompt: Golden wizard scroll firing lightning into a brass/neon mechanical brain
    cards["05_the_prompt"] = _wrap("#4A1E7A", "#24124A", "#FFB703", f'''
      <!-- Mechanical Brain top -->
      <g transform="translate(180,148)">
        <circle cx="-38" cy="-8" r="46" fill="#FF758F" stroke="{INK}" stroke-width="6"/>
        <circle cx="38" cy="-8" r="46" fill="#FF758F" stroke="{INK}" stroke-width="6"/>
        <circle cx="0" cy="-32" r="42" fill="#FF8FA3" stroke="{INK}" stroke-width="6"/>
        <ellipse cx="0" cy="18" rx="68" ry="38" fill="#FF758F" stroke="{INK}" stroke-width="6"/>
        <path d="M-46,-16 Q-20,-34 -6,-10 Q-26,12 -42,4" fill="none" stroke="{INK}" stroke-width="4"/>
        <path d="M46,-16 Q20,-34 6,-10 Q26,12 42,4" fill="none" stroke="{INK}" stroke-width="4"/>
        <circle cx="0" cy="-4" r="20" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
        <circle cx="0" cy="-4" r="8" fill="#00F5D4" stroke="{INK}" stroke-width="3"/>
      </g>
      <!-- Magic Cyan Lightning Bolts -->
      <polygon points="180,200 156,248 178,248 164,296 208,236 184,236" fill="#00F5D4" stroke="{INK}" stroke-width="4"/>
      <!-- Unfurling Golden Scroll -->
      <rect x="64" y="294" width="232" height="120" rx="14" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="44" y="282" width="272" height="28" rx="14" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <rect x="44" y="398" width="272" height="28" rx="14" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <!-- Symbolic rune waves (no text) -->
      <line x1="94" y1="332" x2="266" y2="332" stroke="#9B5DE5" stroke-width="8" stroke-linecap="round"/>
      <line x1="94" y1="356" x2="230" y2="356" stroke="#2EC4B6" stroke-width="8" stroke-linecap="round"/>
      <line x1="94" y1="380" x2="250" y2="380" stroke="#F77F00" stroke-width="8" stroke-linecap="round"/>
      {_sparkles([(58,92,16,"#FFB703"),(306,108,18,"#00F5D4"),(70,242,14,"#FFE66D"),(295,244,15,"#FF758F")])}
    ''', "05")

    # 06_prod_fire: Calm golden retriever in glasses & headset sipping coffee in flames ("This Is Fine")
    cards["06_prod_fire"] = _wrap("#E76F51", "#F4A261", "#FFE66D", f'''
      <!-- Server rack burning in background -->
      <rect x="226" y="64" width="96" height="220" rx="10" fill="#2B2D42" stroke="{INK}" stroke-width="6"/>
      <rect x="242" y="88" width="64" height="18" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <rect x="242" y="118" width="64" height="18" rx="4" fill="#FFB703" stroke="{INK}" stroke-width="3"/>
      <rect x="242" y="148" width="64" height="18" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <!-- Big retro cartoon flames -->
      <path d="M18,320 Q28,175 72,222 Q86,108 140,185 Q176,82 224,176 Q278,104 304,205 Q344,162 346,320 Z" fill="#D62828" stroke="{INK}" stroke-width="6"/>
      <path d="M44,320 Q68,210 112,248 Q144,150 192,226 Q238,162 278,242 Q312,216 324,320 Z" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Calm Golden Dog -->
      <ellipse cx="155" cy="296" rx="58" ry="64" fill="#F4C067" stroke="{INK}" stroke-width="6"/>
      <!-- Ears -->
      <ellipse cx="98" cy="230" rx="22" ry="44" transform="rotate(14 98 230)" fill="#D99B43" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="212" cy="230" rx="22" ry="44" transform="rotate(-14 212 230)" fill="#D99B43" stroke="{INK}" stroke-width="6"/>
      <!-- Head -->
      <circle cx="155" cy="212" r="56" fill="#F4C067" stroke="{INK}" stroke-width="6"/>
      <!-- Headset band -->
      <path d="M98,205 A58,58 0 0,1 212,205" fill="none" stroke="#1D3557" stroke-width="10"/>
      <rect x="86" y="192" width="18" height="34" rx="7" fill="#2EC4B6" stroke="{INK}" stroke-width="4"/>
      <rect x="206" y="192" width="18" height="34" rx="7" fill="#2EC4B6" stroke="{INK}" stroke-width="4"/>
      <!-- Round glasses + serene eyes -->
      <circle cx="134" cy="204" r="16" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <circle cx="176" cy="204" r="16" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <circle cx="134" cy="204" r="6" fill="{INK}"/>
      <circle cx="176" cy="204" r="6" fill="{INK}"/>
      <line x1="150" y1="204" x2="160" y2="204" stroke="{INK}" stroke-width="4"/>
      <!-- Snout + serene smile -->
      <ellipse cx="155" cy="234" rx="28" ry="20" fill="#FFE6B8" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="155" cy="226" rx="11" ry="7" fill="{INK}"/>
      <path d="M138,242 Q155,254 172,242" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <!-- Wooden Desk + Steaming Coffee Mug -->
      <rect x="24" y="346" width="312" height="114" rx="12" fill="#8D5524" stroke="{INK}" stroke-width="6"/>
      <rect x="206" y="294" width="54" height="58" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <path d="M260,308 C280,308 280,336 260,336" fill="none" stroke="{INK}" stroke-width="6"/>
      <path d="M222,282 Q216,262 228,252 M242,282 Q248,262 238,248" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/>
    ''', "06")

    # 10_the_spreadsheet: Sacred glowing green spreadsheet monolith floating in golden clouds
    cards["10_the_spreadsheet"] = _wrap("#1B4332", "#40916C", "#FFE66D", f'''
      <!-- Golden Halo -->
      <circle cx="180" cy="206" r="130" fill="#FFB703" opacity="0.28"/>
      <!-- Floating Emerald Monolith -->
      <rect x="86" y="66" width="188" height="252" rx="16" fill="#2D6A4F" stroke="{INK}" stroke-width="7"/>
      <rect x="102" y="84" width="156" height="216" rx="8" fill="#D8F3DC" stroke="{INK}" stroke-width="5"/>
      <!-- Header bar -->
      <rect x="102" y="84" width="156" height="36" rx="6" fill="#38B000" stroke="{INK}" stroke-width="4"/>
      <!-- Grid lines -->
      <g stroke="#2D6A4F" stroke-width="3">
        <line x1="154" y1="84" x2="154" y2="300"/>
        <line x1="206" y1="84" x2="206" y2="300"/>
        <line x1="102" y1="156" x2="258" y2="156"/>
        <line x1="102" y1="192" x2="258" y2="192"/>
        <line x1="102" y1="228" x2="258" y2="228"/>
        <line x1="102" y1="264" x2="258" y2="264"/>
      </g>
      <!-- Highlighted cell -->
      <rect x="154" y="156" width="52" height="36" fill="#FFB703" opacity="0.85" stroke="{INK}" stroke-width="4"/>
      <!-- Clouds -->
      <g fill="{CREAM}" stroke="{INK}" stroke-width="5">
        <circle cx="68" cy="368" r="38"/>
        <circle cx="118" cy="358" r="44"/>
        <circle cx="180" cy="368" r="46"/>
        <circle cx="242" cy="358" r="44"/>
        <circle cx="294" cy="368" r="38"/>
        <rect x="44" y="370" width="272" height="44" stroke="none"/>
      </g>
      <!-- Tiny worshipping silhouettes holding mugs -->
      <circle cx="122" cy="414" r="14" fill="{INK}"/>
      <path d="M104,462 Q122,424 140,462 Z" fill="{INK}"/>
      <circle cx="238" cy="414" r="14" fill="{INK}"/>
      <path d="M220,462 Q238,424 256,462 Z" fill="{INK}"/>
      {_sparkles([(50,114,16,"#FFE66D"),(312,134,18,"#FFE66D"),(62,270,13,"#D8F3DC"),(304,264,14,"#FFB703")])}
    ''', "10")

    # 11_the_schema: Over-caffeinated raccoon in front of wild red-yarn conspiracy corkboard
    cards["11_the_schema"] = _wrap("#C97B36", "#9E472A", "#FFE66D", f'''
      <!-- Corkboard -->
      <rect x="28" y="34" width="304" height="256" rx="14" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <!-- Sticky notes -->
      <rect x="48" y="54" width="62" height="52" fill="#FFE66D" stroke="{INK}" stroke-width="4" transform="rotate(-5 79 80)"/>
      <rect x="148" y="48" width="68" height="52" fill="#90E0EF" stroke="{INK}" stroke-width="4" transform="rotate(4 182 74)"/>
      <rect x="248" y="56" width="62" height="54" fill="#FFADAD" stroke="{INK}" stroke-width="4" transform="rotate(-3 279 83)"/>
      <rect x="54" y="164" width="64" height="50" fill="#CAFFBF" stroke="{INK}" stroke-width="4" transform="rotate(6 86 189)"/>
      <rect x="244" y="172" width="64" height="52" fill="#FFD6A5" stroke="{INK}" stroke-width="4" transform="rotate(-6 276 198)"/>
      <!-- Frantic red yarn -->
      <g stroke="#E63946" stroke-width="4" fill="none">
        <line x1="78" y1="68" x2="180" y2="62"/>
        <line x1="180" y1="62" x2="276" y2="72"/>
        <line x1="78" y1="68" x2="274" y2="188"/>
        <line x1="276" y1="72" x2="86" y2="182"/>
        <line x1="86" y1="182" x2="180" y2="62"/>
        <line x1="86" y1="182" x2="274" y2="188"/>
      </g>
      <!-- Pins -->
      <circle cx="78" cy="68" r="7" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="180" cy="62" r="7" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="276" cy="72" r="7" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="86" cy="182" r="7" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="274" cy="188" r="7" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <!-- Detective Raccoon -->
      <ellipse cx="180" cy="404" rx="78" ry="66" fill="#457B9D" stroke="{INK}" stroke-width="6"/>
      <polygon points="122,276 108,226 156,252" fill="#8D99AE" stroke="{INK}" stroke-width="6"/>
      <polygon points="238,276 252,226 204,252" fill="#8D99AE" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="306" rx="72" ry="58" fill="#B8C0CC" stroke="{INK}" stroke-width="6"/>
      <!-- Raccoon mask -->
      <ellipse cx="148" cy="300" rx="28" ry="20" fill="#2B2D42" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="212" cy="300" rx="28" ry="20" fill="#2B2D42" stroke="{INK}" stroke-width="4"/>
      <!-- Wild caffeinated eyes -->
      <circle cx="148" cy="298" r="14" fill="#FFF" stroke="{INK}" stroke-width="3"/>
      <circle cx="150" cy="298" r="5" fill="{INK}"/>
      <circle cx="212" cy="298" r="14" fill="#FFF" stroke="{INK}" stroke-width="3"/>
      <circle cx="210" cy="298" r="5" fill="{INK}"/>
      <ellipse cx="180" cy="332" rx="22" ry="15" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <circle cx="180" cy="324" r="8" fill="{INK}"/>
      <!-- Pointing paw -->
      <path d="M250,368 L294,284" stroke="#8D99AE" stroke-width="22" stroke-linecap="round"/>
      <path d="M250,368 L294,284" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
    ''', "11")

    # 12_the_cloud: Fluffy crowned cloud with sunglasses raining gold coins & servers
    cards["12_the_cloud"] = _wrap("#0077B6", "#00B4D8", "#90E0EF", f'''
      <!-- Crown -->
      <polygon points="132,126 144,68 180,104 216,68 228,126" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <circle cx="144" cy="66" r="8" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="216" cy="66" r="8" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <!-- Fluffy Cloud -->
      <g fill="{CREAM}" stroke="{INK}" stroke-width="6">
        <circle cx="96" cy="212" r="56"/>
        <circle cx="152" cy="166" r="64"/>
        <circle cx="222" cy="176" r="58"/>
        <circle cx="268" cy="218" r="50"/>
        <rect x="92" y="210" width="176" height="58" stroke="none"/>
      </g>
      <line x1="88" y1="268" x2="274" y2="268" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <!-- Cool shades on cloud -->
      <rect x="114" y="182" width="56" height="32" rx="8" fill="#141414" stroke="#FFB703" stroke-width="4"/>
      <rect x="190" y="182" width="56" height="32" rx="8" fill="#141414" stroke="#FFB703" stroke-width="4"/>
      <line x1="170" y1="194" x2="190" y2="194" stroke="#FFB703" stroke-width="5"/>
      <path d="M156,232 Q180,250 204,232" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <!-- Raining coins & lightning -->
      <polygon points="108,292 90,342 114,342 100,394 140,328 116,328" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <polygon points="244,292 226,342 250,342 236,394 276,328 252,328" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <circle cx="180" cy="322" r="22" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="180" cy="322" r="12" fill="#FFE66D" stroke="{INK}" stroke-width="3"/>
      <circle cx="152" cy="396" r="18" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="208" cy="414" r="18" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="72" cy="416" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="292" cy="408" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
    ''', "12")

    # 15_on_mute: Expressive speaker in video-call frame + giant red crossed-out microphone
    cards["15_on_mute"] = _wrap("#0096C7", "#023E8A", "#48CAE4", f'''
      <!-- Video call frame -->
      <rect x="34" y="48" width="292" height="332" rx="22" fill="#1D2038" stroke="{INK}" stroke-width="6"/>
      <rect x="48" y="64" width="264" height="258" rx="14" fill="#FFCAD4" stroke="{INK}" stroke-width="4"/>
      <!-- Expressive speaker -->
      <ellipse cx="166" cy="316" rx="74" ry="52" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <circle cx="166" cy="186" r="64" fill="#F4C095" stroke="{INK}" stroke-width="6"/>
      <!-- Hair -->
      <path d="M104,174 C104,116 226,112 230,174 C210,146 130,146 104,174 Z" fill="#2B2D42" stroke="{INK}" stroke-width="5"/>
      <!-- Wide animated eyes & open mouth -->
      <circle cx="142" cy="176" r="11" fill="#FFF" stroke="{INK}" stroke-width="4"/>
      <circle cx="142" cy="176" r="5" fill="{INK}"/>
      <circle cx="190" cy="176" r="11" fill="#FFF" stroke="{INK}" stroke-width="4"/>
      <circle cx="190" cy="176" r="5" fill="{INK}"/>
      <ellipse cx="166" cy="220" rx="22" ry="18" fill="#9E2A2B" stroke="{INK}" stroke-width="5"/>
      <!-- Frantic waving hands -->
      <circle cx="88" cy="250" r="24" fill="#F4C095" stroke="{INK}" stroke-width="5"/>
      <circle cx="244" cy="242" r="24" fill="#F4C095" stroke="{INK}" stroke-width="5"/>
      <!-- Bottom call controls bar -->
      <circle cx="118" cy="350" r="16" fill="#2EC4B6" stroke="{INK}" stroke-width="4"/>
      <circle cx="180" cy="350" r="16" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <circle cx="242" cy="350" r="16" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <!-- Giant Glowing Muted Mic Badge -->
      <circle cx="256" cy="134" r="64" fill="#E63946" stroke="{CREAM}" stroke-width="7"/>
      <circle cx="256" cy="134" r="64" fill="none" stroke="{INK}" stroke-width="5"/>
      <rect x="240" y="96" width="32" height="52" rx="16" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <path d="M226,136 A30,30 0 0,0 286,136" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/>
      <line x1="256" y1="166" x2="256" y2="182" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/>
      <!-- Slash -->
      <line x1="210" y1="88" x2="302" y2="180" stroke="{CREAM}" stroke-width="11" stroke-linecap="round"/>
      <line x1="210" y1="88" x2="302" y2="180" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      {_sparkles([(56,422,16,"#FFE66D"),(304,424,18,"#FF5D8F")])}
    ''', "15")

    # 16_the_meeting: Millennial skeleton in hoodie waiting forever at laptop + huge spinning clock
    cards["16_the_meeting"] = _wrap("#5A189A", "#3C096C", "#C77DFF", f'''
      <!-- Huge Wall Clock -->
      <circle cx="262" cy="108" r="58" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <circle cx="262" cy="108" r="46" fill="none" stroke="#9B5DE5" stroke-width="4" stroke-dasharray="6 10"/>
      <line x1="262" y1="108" x2="262" y2="74" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <line x1="262" y1="108" x2="294" y2="122" stroke="#E63946" stroke-width="5" stroke-linecap="round"/>
      <!-- Skeleton in cozy teal hoodie -->
      <path d="M88,366 C88,266 244,266 244,366 Z" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <!-- Skull -->
      <ellipse cx="166" cy="196" rx="58" ry="56" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="134" y="232" width="64" height="34" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <!-- Headphones -->
      <path d="M104,192 A62,62 0 0,1 228,192" fill="none" stroke="#FFB703" stroke-width="11"/>
      <rect x="92" y="176" width="22" height="40" rx="8" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <rect x="218" y="176" width="22" height="40" rx="8" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <!-- Hollow eyes -->
      <circle cx="144" cy="192" r="16" fill="{INK}"/>
      <circle cx="188" cy="192" r="16" fill="{INK}"/>
      <polygon points="166,208 158,224 174,224" fill="{INK}"/>
      <!-- Teeth -->
      <line x1="150" y1="234" x2="150" y2="264" stroke="{INK}" stroke-width="4"/>
      <line x1="166" y1="234" x2="166" y2="264" stroke="{INK}" stroke-width="4"/>
      <line x1="182" y1="234" x2="182" y2="264" stroke="{INK}" stroke-width="4"/>
      <!-- Cobweb -->
      <path d="M40,36 L98,94 M40,76 L102,42 M66,36 L66,102" stroke="{CREAM}" stroke-width="3" opacity="0.6"/>
      <!-- Desk + Laptop + Cold Coffee -->
      <rect x="26" y="362" width="308" height="92" rx="12" fill="#495057" stroke="{INK}" stroke-width="6"/>
      <polygon points="88,362 112,292 246,292 232,362" fill="#90E0EF" stroke="{INK}" stroke-width="6"/>
      <rect x="262" y="318" width="44" height="44" rx="8" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      {_sparkles([(58,154,14,"#FFE66D"),(310,240,15,"#FF8FA3")])}
    ''', "16")

    # 17_el_chisme: Two mischievous raccoons whispering behind laptops with steaming tea cups
    cards["17_el_chisme"] = _wrap("#D81159", "#FF5D8F", "#FFE66D", f'''
      <!-- Dramatic Speech Sparks -->
      <circle cx="180" cy="112" r="46" fill="#FFE66D" stroke="{INK}" stroke-width="5"/>
      <circle cx="164" cy="112" r="7" fill="{INK}"/>
      <circle cx="180" cy="112" r="7" fill="{INK}"/>
      <circle cx="196" cy="112" r="7" fill="{INK}"/>
      <!-- Left Raccoon -->
      <polygon points="64,192 54,152 94,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <polygon points="148,192 158,152 118,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="106" cy="224" rx="58" ry="48" fill="#B8C0CC" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="86" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <ellipse cx="128" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <circle cx="92" cy="218" r="8" fill="#FFF"/><circle cx="95" cy="218" r="4" fill="{INK}"/>
      <circle cx="132" cy="218" r="8" fill="#FFF"/><circle cx="135" cy="218" r="4" fill="{INK}"/>
      <!-- Right Raccoon -->
      <polygon points="212,192 202,152 242,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <polygon points="296,192 306,152 266,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="254" cy="224" rx="58" ry="48" fill="#B8C0CC" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="232" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <ellipse cx="274" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <circle cx="228" cy="218" r="8" fill="#FFF"/><circle cx="225" cy="218" r="4" fill="{INK}"/>
      <circle cx="268" cy="218" r="8" fill="#FFF"/><circle cx="265" cy="218" r="4" fill="{INK}"/>
      <!-- Whispering laptops -->
      <polygon points="34,358 54,268 172,268 162,358" fill="#2EC4B6" stroke="{INK}" stroke-width="6"/>
      <polygon points="198,358 188,268 306,268 326,358" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <!-- Steaming teacups ("spilling the tea") -->
      <path d="M58,366 L122,366 L112,418 L68,418 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <path d="M238,366 L302,366 L292,418 L248,418 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="90" cy="422" rx="44" ry="10" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="270" cy="422" rx="44" ry="10" fill="#90E0EF" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(50,82,15,"#FFE66D"),(312,86,16,"#90E0EF")])}
    ''', "17")

    # 18_side_quest: RPG adventurer straying off main road toward giant golden exclamation mark
    cards["18_side_quest"] = _wrap("#1B4332", "#2D6A4F", "#95D5B2", f'''
      <!-- Main straight boring gray road going left -->
      <polygon points="16,480 96,480 144,240 112,240" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <!-- Sparkling golden side trail going right -->
      <path d="M108,480 C150,390 250,375 266,274" fill="none" stroke="#FFB703" stroke-width="34" stroke-linecap="round"/>
      <path d="M108,480 C150,390 250,375 266,274" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="10 10"/>
      <!-- Giant Floating Golden Exclamation Mark Quest Marker -->
      <rect x="242" y="54" width="44" height="122" rx="22" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <circle cx="264" cy="212" r="24" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <!-- Adventurer in hoodie + backpack + glowing sword -->
      <circle cx="154" cy="256" r="34" fill="#F4C095" stroke="{INK}" stroke-width="6"/>
      <path d="M122,250 C124,210 186,210 190,248 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <!-- Backpack -->
      <rect x="92" y="294" width="44" height="72" rx="14" fill="#BC4749" stroke="{INK}" stroke-width="5"/>
      <!-- Tunic/Hoodie -->
      <rect x="122" y="290" width="66" height="84" rx="18" fill="#00B4D8" stroke="{INK}" stroke-width="6"/>
      <!-- Legs striding toward quest -->
      <line x1="142" y1="374" x2="124" y2="438" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
      <line x1="170" y1="374" x2="200" y2="434" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
      <!-- Glowing sword -->
      <line x1="194" y1="318" x2="246" y2="262" stroke="#90E0EF" stroke-width="14" stroke-linecap="round"/>
      <line x1="194" y1="318" x2="246" y2="262" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      {_sparkles([(196,86,16,"#FFE66D"),(318,128,17,"#FFE66D"),(64,158,14,"#95D5B2")])}
    ''', "18")

    # 21_main_character: Ultra-cool stylish cat in Y2K pink shades & puffer jacket under spotlight
    cards["21_main_character"] = _wrap("#FF5D8F", "#FF97B7", "#FFE66D", f'''
      <!-- Dramatic Spotlight Cone -->
      <polygon points="180,0 52,480 308,480" fill="#FFF4DC" opacity="0.24"/>
      <!-- Puffer jacket body -->
      <ellipse cx="180" cy="368" rx="92" ry="86" fill="#00B4D8" stroke="{INK}" stroke-width="6"/>
      <path d="M102,334 Q180,352 258,334 M94,376 Q180,394 266,376" fill="none" stroke="{INK}" stroke-width="5"/>
      <!-- Cat ears -->
      <polygon points="108,162 92,84 156,126" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="252,162 268,84 204,126" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Cat head -->
      <ellipse cx="180" cy="198" rx="78" ry="68" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <!-- Chunky headphones -->
      <rect x="86" y="168" width="24" height="54" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <rect x="250" y="168" width="24" height="54" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <!-- Y2K Pink Tinted Shades -->
      <rect x="114" y="172" width="58" height="34" rx="14" fill="#FF006E" stroke="{CREAM}" stroke-width="4"/>
      <rect x="188" y="172" width="58" height="34" rx="14" fill="#FF006E" stroke="{CREAM}" stroke-width="4"/>
      <line x1="172" y1="186" x2="188" y2="186" stroke="{CREAM}" stroke-width="5"/>
      <!-- Smug cat grin + whiskers -->
      <polygon points="180,214 170,226 190,226" fill="#FF5D8F" stroke="{INK}" stroke-width="3"/>
      <path d="M162,238 Q180,248 198,238" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <g stroke="{INK}" stroke-width="4" stroke-linecap="round">
        <line x1="76" y1="212" x2="122" y2="218"/>
        <line x1="78" y1="230" x2="122" y2="228"/>
        <line x1="284" y1="212" x2="238" y2="218"/>
        <line x1="282" y1="230" x2="238" y2="228"/>
      </g>
      {_sparkles([(58,94,18,"#FFE66D"),(308,112,20,"#FFF4DC"),(56,304,15,"#FFE66D"),(306,320,16,"#90E0EF")])}
    ''', "21")

    # 22_the_wifi: Hand holding laptop desperately skyward chasing 1 flickering bar in stormy clouds
    cards["22_the_wifi"] = _wrap("#1D3557", "#0B132B", "#48CAE4", f'''
      <!-- Stormy clouds -->
      <g fill="#457B9D" stroke="{INK}" stroke-width="5">
        <circle cx="88" cy="96" r="46"/>
        <circle cx="152" cy="84" r="54"/>
        <circle cx="222" cy="88" r="50"/>
        <circle cx="278" cy="102" r="40"/>
      </g>
      <!-- Flickering Wi-Fi Arcs (top 2 dashed/faded, bottom dot glowing!) -->
      <path d="M98,176 A114,114 0 0,1 262,176" fill="none" stroke="#90E0EF" stroke-width="12" stroke-linecap="round" stroke-dasharray="18 14" opacity="0.38"/>
      <path d="M126,214 A76,76 0 0,1 234,214" fill="none" stroke="#48CAE4" stroke-width="12" stroke-linecap="round" stroke-dasharray="14 12" opacity="0.62"/>
      <path d="M154,250 A40,40 0 0,1 206,250" fill="none" stroke="#00F5D4" stroke-width="12" stroke-linecap="round"/>
      <circle cx="180" cy="276" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Laptop held high toward sky -->
      <polygon points="82,354 106,304 254,304 278,354" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="116" y="314" width="128" height="32" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <rect x="74" y="354" width="212" height="18" rx="6" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <!-- Reaching arms -->
      <path d="M126,480 L132,372" stroke="#F4C095" stroke-width="26" stroke-linecap="round"/>
      <path d="M126,480 L132,372" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <path d="M234,480 L228,372" stroke="#F4C095" stroke-width="26" stroke-linecap="round"/>
      <path d="M234,480 L228,372" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      {_sparkles([(56,220,14,"#FFE66D"),(308,214,16,"#00F5D4")])}
    ''', "22")

    # 23_brain_rot: Hypnotized pink cartoon brain with headphones in psychedelic spiral + frogs & hearts
    cards["23_brain_rot"] = _wrap("#7209B7", "#F72585", "#4CC9F0", f'''
      <!-- Hypno concentric rings -->
      <circle cx="180" cy="228" r="150" fill="none" stroke="#4CC9F0" stroke-width="14" stroke-dasharray="28 16"/>
      <circle cx="180" cy="228" r="118" fill="none" stroke="#FFE66D" stroke-width="10" stroke-dasharray="20 14"/>
      <!-- Headphones -->
      <path d="M88,218 A92,92 0 0,1 272,218" fill="none" stroke="#00F5D4" stroke-width="14"/>
      <rect x="66" y="196" width="28" height="62" rx="12" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="266" y="196" width="28" height="62" rx="12" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Pink Brain -->
      <g fill="#FF8FA3" stroke="{INK}" stroke-width="6">
        <circle cx="136" cy="212" r="54"/>
        <circle cx="224" cy="212" r="54"/>
        <circle cx="180" cy="176" r="52"/>
        <ellipse cx="180" cy="252" rx="78" ry="48"/>
      </g>
      <!-- Spiral hypnotized eyes -->
      <circle cx="148" cy="228" r="24" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <circle cx="148" cy="228" r="14" fill="none" stroke="#F72585" stroke-width="5"/>
      <circle cx="148" cy="228" r="5" fill="{INK}"/>
      <circle cx="212" cy="228" r="24" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <circle cx="212" cy="228" r="14" fill="none" stroke="#4CC9F0" stroke-width="5"/>
      <circle cx="212" cy="228" r="5" fill="{INK}"/>
      <!-- Goofy happy tongue -->
      <path d="M164,268 Q180,284 196,268" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <!-- Floating hearts & mini frog icon -->
      <circle cx="72" cy="368" r="24" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <circle cx="62" cy="348" r="9" fill="#38B000" stroke="{INK}" stroke-width="4"/>
      <circle cx="82" cy="348" r="9" fill="#38B000" stroke="{INK}" stroke-width="4"/>
      <path d="M284,360 C272,340 248,354 260,374 L284,398 L308,374 C320,354 296,340 284,360 Z" fill="#FF4D6D" stroke="{INK}" stroke-width="5"/>
      {_sparkles([(72,82,16,"#FFE66D"),(294,88,18,"#00F5D4"),(180,398,18,"#FFE66D")])}
    ''', "23")

    # 24_the_burnout: Pastel candle tilted burning wildly at BOTH ends + low-battery icon
    cards["24_the_burnout"] = _wrap("#2B2D42", "#590D22", "#FF758F", f'''
      <!-- Low Battery Icon floating above -->
      <rect x="118" y="54" width="114" height="52" rx="10" fill="#1D2038" stroke="{CREAM}" stroke-width="5"/>
      <rect x="232" y="68" width="14" height="24" rx="4" fill="{CREAM}"/>
      <rect x="128" y="64" width="22" height="32" rx="4" fill="#E63946"/>
      <!-- Tilted Candle Burning at BOTH Ends -->
      <g transform="rotate(-24 180 278)">
        <!-- Left flame -->
        <path d="M52,278 Q12,248 22,278 Q12,308 52,278 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="42" cy="278" rx="16" ry="11" fill="#FFE66D"/>
        <!-- Right flame -->
        <path d="M308,278 Q348,248 338,278 Q348,308 308,278 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="318" cy="278" rx="16" ry="11" fill="#FFE66D"/>
        <!-- Wicks -->
        <line x1="52" y1="278" x2="72" y2="278" stroke="{INK}" stroke-width="6"/>
        <line x1="288" y1="278" x2="308" y2="278" stroke="{INK}" stroke-width="6"/>
        <!-- Candle body -->
        <rect x="70" y="242" width="220" height="72" rx="14" fill="#FFF4DC" stroke="{INK}" stroke-width="6"/>
        <!-- Dripping wax -->
        <path d="M96,314 Q104,352 118,314 M222,314 Q234,358 248,314" fill="#FFF4DC" stroke="{INK}" stroke-width="5"/>
      </g>
      <!-- Desk surface -->
      <rect x="28" y="388" width="304" height="68" rx="12" fill="#8D5524" stroke="{INK}" stroke-width="6"/>
      {_sparkles([(58,156,16,"#FFB703"),(302,152,16,"#FF758F")])}
    ''', "24")

    # 28_the_empanada: Crispy golden crescent Colombian empanada + green ají bowl + lime
    cards["28_the_empanada"] = _wrap("#C1121F", "#E63946", "#FFB703", f'''
      <!-- Decorative ceramic plate -->
      <ellipse cx="180" cy="316" rx="148" ry="86" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="316" rx="122" ry="64" fill="#90E0EF" stroke="#0077B6" stroke-width="5" stroke-dasharray="12 8"/>
      <!-- Heroic Golden Empanada -->
      <path d="M58,286 C64,148 296,148 302,286 C260,334 100,334 58,286 Z" fill="#F4A261" stroke="{INK}" stroke-width="7"/>
      <path d="M74,274 C82,168 278,168 286,274 C244,310 116,310 74,274 Z" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <!-- Crispy crimped edge bumps -->
      <path d="M64,284 Q96,304 128,308 Q180,318 232,308 Q264,304 296,284" fill="none" stroke="#B5651D" stroke-width="10" stroke-dasharray="14 8" stroke-linecap="round"/>
      <!-- Bowl of vibrant green Ají salsa -->
      <path d="M66,356 L166,356 L152,418 L80,418 Z" fill="#D62828" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="116" cy="356" rx="50" ry="18" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <circle cx="102" cy="354" r="6" fill="#E63946"/>
      <circle cx="132" cy="358" r="5" fill="#FFE66D"/>
      <!-- Fresh Lime Wedge -->
      <path d="M204,382 A54,54 0 0,0 302,382 Z" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <path d="M214,382 A44,44 0 0,0 292,382 Z" fill="#9EF01A" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(62,102,18,"#FFE66D"),(298,108,20,"#FFF4DC"),(180,82,15,"#FFE66D")])}
    ''', "28")

    # 29_el_sombrero: Iconic Colombian Sombrero Vueltiao with geometric black/cream weave + music notes
    cards["29_el_sombrero"] = _wrap("#0096C7", "#2EC4B6", "#FFB703", f'''
      <!-- Floating Musical Notes & Confetti -->
      <g fill="#FFB703" stroke="{INK}" stroke-width="4">
        <circle cx="72" cy="112" r="14"/><rect x="82" y="58" width="8" height="54"/>
        <circle cx="288" cy="108" r="14"/><rect x="298" y="54" width="8" height="54"/>
      </g>
      <circle cx="132" cy="78" r="9" fill="#FF006E" stroke="{INK}" stroke-width="3"/>
      <circle cx="238" cy="74" r="10" fill="#FFE66D" stroke="{INK}" stroke-width="3"/>
      <!-- Sombrero Vueltiao tilted jauntily -->
      <g transform="rotate(-11 180 245)">
        <!-- Wide woven brim -->
        <ellipse cx="180" cy="272" rx="154" ry="64" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
        <ellipse cx="180" cy="272" rx="134" ry="50" fill="none" stroke="{INK}" stroke-width="11" stroke-dasharray="16 12"/>
        <ellipse cx="180" cy="272" rx="108" ry="38" fill="none" stroke="{INK}" stroke-width="6"/>
        <!-- Crown -->
        <path d="M98,256 C104,142 256,142 262,256 Z" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
        <!-- Classic black diamond/zigzag vueltiao bands -->
        <polygon points="104,232 126,204 148,232 170,204 192,232 214,204 236,232 256,214 258,248 102,248" fill="{INK}"/>
        <path d="M126,184 L152,162 L180,184 L208,162 L234,184" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>
      </g>
      <!-- Festive accordion hint / party ribbons bottom -->
      <path d="M52,374 Q116,342 180,378 Q244,414 308,370" fill="none" stroke="#FFB703" stroke-width="12" stroke-linecap="round"/>
      <path d="M62,414 Q130,382 192,418 Q254,448 308,412" fill="none" stroke="#E63946" stroke-width="10" stroke-linecap="round"/>
      {_sparkles([(56,336,15,"#FFE66D"),(308,330,17,"#FFF4DC")])}
    ''', "29")

    # 30_bandeja_paisa: Mythical overflowing Colombian platter feast!
    cards["30_bandeja_paisa"] = _wrap("#E76F51", "#F4A261", "#FFE66D", f'''
      <!-- Huge Oval Platter -->
      <ellipse cx="180" cy="256" rx="154" ry="158" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="180" cy="256" rx="134" ry="138" fill="#2A9D8F" stroke="{INK}" stroke-width="5"/>
      <!-- Rice mound -->
      <ellipse cx="136" cy="186" rx="58" ry="44" fill="#FFFDF7" stroke="{INK}" stroke-width="5"/>
      <!-- Red Beans bowl -->
      <circle cx="232" cy="188" r="46" fill="#7F1D1D" stroke="{INK}" stroke-width="5"/>
      <circle cx="222" cy="180" r="7" fill="#B91C1C"/><circle cx="242" cy="196" r="7" fill="#B91C1C"/>
      <!-- Golden Arepa -->
      <circle cx="106" cy="282" r="44" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Crispy Chicharrón strip -->
      <rect x="130" y="318" width="136" height="38" rx="14" fill="#B5651D" stroke="{INK}" stroke-width="5" transform="rotate(-8 198 337)"/>
      <!-- Sweet Plantain (Tajada) -->
      <ellipse cx="256" cy="276" rx="26" ry="50" fill="#FB8500" stroke="{INK}" stroke-width="5" transform="rotate(20 256 276)"/>
      <!-- Sliced Avocado -->
      <ellipse cx="104" cy="218" rx="26" ry="42" fill="#38B000" stroke="{INK}" stroke-width="5" transform="rotate(-24 104 218)"/>
      <ellipse cx="106" cy="222" rx="16" ry="26" fill="#9EF01A"/>
      <!-- Sunny-Side-Up Fried Egg crowning the center! -->
      <path d="M138,242 C136,204 218,200 226,242 C232,276 196,294 166,284 C140,280 136,262 138,242 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <circle cx="182" cy="246" r="22" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(48,74,18,"#FFE66D"),(314,82,18,"#FFE66D"),(54,424,15,"#FFF4DC"),(308,420,16,"#90E0EF")])}
    ''', "30")

    # 33_chicken_bus: Dazzling colorful Guatemalan camioneta cruising mountain highway!
    cards["33_chicken_bus"] = _wrap("#0077B6", "#00B4D8", "#FFE66D", f'''
      <!-- Green Mountains -->
      <polygon points="0,334 114,174 226,334" fill="#2D6A4F" stroke="{INK}" stroke-width="5"/>
      <polygon points="146,334 264,152 360,334" fill="#40916C" stroke="{INK}" stroke-width="5"/>
      <!-- Winding Highway -->
      <polygon points="0,330 360,330 360,480 0,480" fill="#343A40" stroke="{INK}" stroke-width="5"/>
      <line x1="180" y1="340" x2="180" y2="480" stroke="#FFB703" stroke-width="8" stroke-dasharray="18 14"/>
      <!-- Luggage on roof rack -->
      <rect x="94" y="132" width="172" height="36" rx="8" fill="#9B5DE5" stroke="{INK}" stroke-width="5"/>
      <rect x="112" y="114" width="66" height="32" rx="6" fill="#06D6A0" stroke="{INK}" stroke-width="5"/>
      <rect x="186" y="118" width="62" height="28" rx="6" fill="#FF006E" stroke="{INK}" stroke-width="5"/>
      <!-- Colorful Camioneta Body (Front View) -->
      <rect x="66" y="164" width="228" height="218" rx="28" fill="#FFB703" stroke="{INK}" stroke-width="7"/>
      <!-- Festive painted stripes -->
      <rect x="66" y="256" width="228" height="28" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <rect x="66" y="284" width="228" height="22" fill="#00B4D8" stroke="{INK}" stroke-width="4"/>
      <!-- Split Windshield -->
      <rect x="86" y="182" width="90" height="62" rx="10" fill="#90E0EF" stroke="{INK}" stroke-width="5"/>
      <rect x="184" y="182" width="90" height="62" rx="10" fill="#90E0EF" stroke="{INK}" stroke-width="5"/>
      <!-- Chrome Grill & Headlights -->
      <rect x="122" y="318" width="116" height="44" rx="8" fill="#E9ECEF" stroke="{INK}" stroke-width="5"/>
      <line x1="122" y1="334" x2="238" y2="334" stroke="{INK}" stroke-width="4"/>
      <line x1="122" y1="348" x2="238" y2="348" stroke="{INK}" stroke-width="4"/>
      <circle cx="94" cy="340" r="16" fill="#FFE66D" stroke="{INK}" stroke-width="5"/>
      <circle cx="266" cy="340" r="16" fill="#FFE66D" stroke="{INK}" stroke-width="5"/>
      <!-- Chrome Bumper & Tires -->
      <rect x="52" y="372" width="256" height="24" rx="10" fill="#DEE2E6" stroke="{INK}" stroke-width="6"/>
      <rect x="76" y="396" width="46" height="36" rx="10" fill="#1B1624"/>
      <rect x="238" y="396" width="46" height="36" rx="10" fill="#1B1624"/>
      {_sparkles([(48,86,16,"#FFE66D"),(314,94,18,"#FFE66D")])}
    ''', "33")

    # 34_the_tamal: Festive Guatemalan/LATAM tamal unwrapping out of glossy green banana leaf
    cards["34_the_tamal"] = _wrap("#800F2F", "#A4133C", "#FFB703", f'''
      <!-- Golden Steam Ribbons -->
      <path d="M138,164 C116,118 164,102 144,54" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
      <path d="M180,152 C164,102 214,92 188,38" fill="none" stroke="#FFE66D" stroke-width="12" stroke-linecap="round"/>
      <path d="M222,164 C202,120 248,104 228,58" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
      <!-- Unfolding Glossy Banana Leaves -->
      <path d="M40,298 C66,184 146,166 180,218 C214,166 294,184 320,298 C274,394 86,394 40,298 Z" fill="#2D6A4F" stroke="{INK}" stroke-width="7"/>
      <path d="M62,310 C84,218 276,218 298,310 C266,386 94,386 62,310 Z" fill="#40916C" stroke="{INK}" stroke-width="5"/>
      <!-- Warm Masa Tamal with rich red recado sauce -->
      <rect x="108" y="216" width="144" height="118" rx="28" fill="#F4D58D" stroke="{INK}" stroke-width="6"/>
      <path d="M126,238 Q180,214 234,242 Q220,278 180,282 Q134,284 126,238 Z" fill="#D62828" stroke="{INK}" stroke-width="4"/>
      <circle cx="164" cy="256" r="10" fill="#38B000" stroke="{INK}" stroke-width="3"/>
      <circle cx="198" cy="252" r="9" fill="#FFB703" stroke="{INK}" stroke-width="3"/>
      <!-- Rustic tie string -->
      <path d="M74,344 Q180,390 286,344" fill="none" stroke="#DDA15E" stroke-width="10" stroke-linecap="round"/>
      <circle cx="180" cy="366" r="12" fill="#DDA15E" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(58,128,16,"#FFE66D"),(304,136,18,"#FFE66D"),(64,412,14,"#FFF4DC"),(298,408,16,"#FFE66D")])}
    ''', "34")

    # 35_iced_coffee: Iconic tall iced coffee cup with oat-milk marbling, ice cubes & green straw
    cards["35_iced_coffee"] = _wrap("#FF758F", "#FF8FA3", "#90E0EF", f'''
      <!-- Green Straw -->
      <line x1="196" y1="36" x2="174" y2="210" stroke="#2EC4B6" stroke-width="20" stroke-linecap="round"/>
      <line x1="196" y1="36" x2="174" y2="210" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <!-- Dome Lid -->
      <path d="M96,158 C104,96 256,96 264,158 Z" fill="#E0FBFC" opacity="0.88" stroke="{INK}" stroke-width="6"/>
      <!-- Tall Clear Cup -->
      <polygon points="94,160 266,160 238,432 122,432" fill="#6F4E37" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
      <!-- Creamy Oat Milk Swirls -->
      <path d="M104,230 C148,198 208,268 256,222 L248,308 C200,342 152,286 112,324 Z" fill="#FFF4DC" opacity="0.9"/>
      <path d="M116,356 C164,330 202,384 242,358 L236,426 L124,426 Z" fill="#C68B59"/>
      <!-- Chunky Ice Cubes -->
      <rect x="116" y="176" width="44" height="44" rx="8" fill="#E0FBFC" opacity="0.88" stroke="{INK}" stroke-width="4" transform="rotate(-10 138 198)"/>
      <rect x="174" y="180" width="46" height="44" rx="8" fill="#E0FBFC" opacity="0.88" stroke="{INK}" stroke-width="4" transform="rotate(12 197 202)"/>
      <rect x="148" y="232" width="42" height="42" rx="8" fill="#E0FBFC" opacity="0.82" stroke="{INK}" stroke-width="4" transform="rotate(6 169 253)"/>
      <!-- Rim -->
      <rect x="86" y="148" width="188" height="22" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <!-- Frosty condensation drops -->
      <circle cx="80" cy="252" r="9" fill="#90E0EF" stroke="{INK}" stroke-width="3"/>
      <circle cx="282" cy="276" r="10" fill="#90E0EF" stroke="{INK}" stroke-width="3"/>
      {_sparkles([(56,108,16,"#FFE66D"),(308,118,18,"#FFE66D"),(58,386,14,"#FFF4DC"),(302,390,15,"#FFE66D")])}
    ''', "35")

    # 36_road_trip: Retro American desert sunset highway + vintage convertible + palm silhouettes
    cards["36_road_trip"] = _wrap("#7209B7", "#F77F00", "#FFE66D", f'''
      <!-- Giant Sunset Sun -->
      <circle cx="180" cy="204" r="92" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="82" y="212" width="196" height="10" fill="#F77F00"/>
      <rect x="82" y="234" width="196" height="12" fill="#E63946"/>
      <!-- Red Rock Mesas -->
      <polygon points="0,276 46,210 112,210 136,276" fill="#9E2A2B" stroke="{INK}" stroke-width="5"/>
      <polygon points="224,276 254,198 318,198 360,276" fill="#9E2A2B" stroke="{INK}" stroke-width="5"/>
      <!-- Desert floor & vanishing highway -->
      <rect x="0" y="274" width="360" height="206" fill="#E76F51" stroke="{INK}" stroke-width="5"/>
      <polygon points="154,274 206,274 338,480 22,480" fill="#2B2D42" stroke="{INK}" stroke-width="5"/>
      <line x1="180" y1="286" x2="180" y2="480" stroke="#FFB703" stroke-width="9" stroke-dasharray="20 14"/>
      <!-- Palm silhouettes -->
      <path d="M56,282 Q48,200 66,154" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>
      <path d="M66,154 Q30,142 22,168 M66,154 Q98,136 112,162 M66,154 Q64,120 42,118" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
      <path d="M308,282 Q314,200 296,154" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>
      <path d="M296,154 Q332,142 340,168 M296,154 Q264,136 250,162 M296,154 Q298,120 320,118" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
      <!-- Retro Turquoise Convertible (rear view cruising into sunset!) -->
      <rect x="94" y="348" width="172" height="58" rx="18" fill="#2EC4B6" stroke="{INK}" stroke-width="6"/>
      <polygon points="116,348 130,312 230,312 244,348" fill="#90E0EF" stroke="{INK}" stroke-width="5"/>
      <circle cx="120" cy="376" r="12" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <circle cx="240" cy="376" r="12" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <rect x="152" y="370" width="56" height="20" rx="4" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <rect x="106" y="406" width="32" height="22" rx="6" fill="{INK}"/>
      <rect x="222" y="406" width="32" height="22" rx="6" fill="{INK}"/>
      {_sparkles([(180,68,16,"#FFE66D"),(106,88,12,"#FFF4DC"),(256,84,12,"#FFF4DC")])}
    ''', "36")

    return cards


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svgs = build_svgs()
    for slug, content in svgs.items():
        webp_path = OUT_DIR / f"{slug}.webp"
        svg_path = OUT_DIR / f"{slug}.svg"
        svg_path.write_text(content, encoding="utf-8")
        status = "fallback kept (webp exists)" if webp_path.exists() else "active"
        print(f"[SVG] {slug}.svg ({status})")
    print(f"Generated {len(svgs)} retro screenprint SVGs.")


if __name__ == "__main__":
    main()
