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
        parts.append(
            f'<polygon points="{cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" '
            f'fill="{color}" opacity="0.32"/>'
        )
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

    # 03_botzy: Adorable cheeky friendly automation mascot bot flying with cape & lightning bolt!
    cards["03_botzy"] = _wrap("#0077B6", "#00B4D8", "#FFE66D", f'''
      <!-- Superhero red cape billowing -->
      <path d="M126,238 C52,256 34,334 54,394 C110,368 156,374 180,352 C204,374 250,368 306,394 C326,334 308,256 234,238 Z" fill="#E63946" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Glowing Antenna -->
      <line x1="180" y1="76" x2="180" y2="118" stroke="{INK}" stroke-width="7"/>
      <circle cx="180" cy="64" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Sleek rounded mascot head -->
      <rect x="96" y="114" width="168" height="118" rx="42" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <!-- Ear pods -->
      <rect x="74" y="152" width="22" height="44" rx="10" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="264" y="152" width="22" height="44" rx="10" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Glowing visor face -->
      <rect x="114" y="136" width="132" height="72" rx="24" fill="#14213D" stroke="{INK}" stroke-width="5"/>
      <!-- Happy cyan digital winking/smiling eyes -->
      <circle cx="152" cy="166" r="14" fill="#00F5D4"/>
      <circle cx="156" cy="162" r="5" fill="#FFF"/>
      <path d="M194,168 Q208,150 222,168" fill="none" stroke="#00F5D4" stroke-width="8" stroke-linecap="round"/>
      <path d="M164,192 Q180,204 196,192" fill="none" stroke="#FFE66D" stroke-width="5" stroke-linecap="round"/>
      <!-- Mascot body with gold bolt emblem -->
      <rect x="118" y="242" width="124" height="116" rx="34" fill="#90E0EF" stroke="{INK}" stroke-width="6"/>
      <circle cx="180" cy="298" r="32" fill="#14213D" stroke="{INK}" stroke-width="5"/>
      <polygon points="184,274 166,302 180,302 174,324 196,294 182,294" fill="#FFB703" stroke="{INK}" stroke-width="3"/>
      <!-- Waving arms -->
      <path d="M116,274 C76,262 66,226 84,210" fill="none" stroke="{CREAM}" stroke-width="20" stroke-linecap="round"/>
      <path d="M116,274 C76,262 66,226 84,210" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M244,274 C284,262 294,226 276,210" fill="none" stroke="{CREAM}" stroke-width="20" stroke-linecap="round"/>
      <path d="M244,274 C284,262 294,226 276,210" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <!-- Rocket hover boost underneath -->
      <path d="M150,362 L180,434 L210,362 Z" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <path d="M164,362 L180,408 L196,362 Z" fill="#E63946"/>
      {_sparkles([(56,96,17,"#FFE66D"),(308,108,18,"#00F5D4"),(70,418,14,"#FFF4DC"),(298,414,15,"#FFE66D")])}
    ''', "03")

    # 04_the_bug: Smug neon-emerald beetle in sunglasses lounging in swivel chair
    cards["04_the_bug"] = _wrap("#1D2D50", "#3D1E3A", "#E63946", f'''
      <g stroke="#FFB703" stroke-width="4" fill="none" opacity="0.6">
        <polyline points="20,90 80,90 105,115"/>
        <polyline points="340,100 280,100 255,125"/>
        <polyline points="30,360 95,360 120,335"/>
        <polyline points="330,350 265,350 240,325"/>
      </g>
      <path d="M44,82 A20,20 0 0,1 84,82 Z" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <path d="M276,82 A20,20 0 0,1 316,82 Z" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <rect x="92" y="130" width="176" height="225" rx="34" fill="#9E2A2B" stroke="{INK}" stroke-width="6"/>
      <rect x="110" y="150" width="140" height="182" rx="24" fill="#BC4749" stroke="{INK}" stroke-width="4"/>
      <rect x="170" y="360" width="20" height="65" fill="#495057" stroke="{INK}" stroke-width="5"/>
      <line x1="115" y1="425" x2="245" y2="425" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
      <ellipse cx="180" cy="272" rx="76" ry="96" fill="#06D6A0" stroke="{INK}" stroke-width="6"/>
      <line x1="180" y1="210" x2="180" y2="368" stroke="{INK}" stroke-width="5"/>
      <circle cx="145" cy="262" r="14" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <circle cx="215" cy="262" r="14" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <circle cx="152" cy="316" r="11" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <circle cx="208" cy="316" r="11" fill="#1B9AAA" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="180" cy="176" rx="54" ry="42" fill="#05B384" stroke="{INK}" stroke-width="6"/>
      <path d="M150,140 C130,100 105,100 96,116" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <path d="M210,140 C230,100 255,100 264,116" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <rect x="132" y="156" width="42" height="24" rx="6" fill="#141414" stroke="{CREAM}" stroke-width="3"/>
      <rect x="186" y="156" width="42" height="24" rx="6" fill="#141414" stroke="{CREAM}" stroke-width="3"/>
      <line x1="174" y1="166" x2="186" y2="166" stroke="{CREAM}" stroke-width="4"/>
      <path d="M156,196 Q180,210 206,194" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>
      <path d="M108,248 Q64,230 56,260" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <path d="M252,248 Q296,230 304,260" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <path d="M108,305 Q64,312 60,342" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <path d="M252,305 Q296,312 300,342" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      {_sparkles([(56,162,13,"#FFB703"),(304,172,14,"#06D6A0")])}
    ''', "04")

    # 05_hacker: Mysterious hooded hacker with glowing matrix green glasses & neon laptop!
    cards["05_hacker"] = _wrap("#0B132B", "#14213D", "#38B000", f'''
      <!-- Matrix rain bars (pure graphic shapes, zero text) -->
      <g stroke="#38B000" stroke-width="5" stroke-linecap="round" opacity="0.55">
        <line x1="48" y1="42" x2="48" y2="132" stroke-dasharray="10 12"/>
        <line x1="88" y1="26" x2="88" y2="108" stroke-dasharray="8 10"/>
        <line x1="276" y1="34" x2="276" y2="124" stroke-dasharray="10 12"/>
        <line x1="312" y1="54" x2="312" y2="156" stroke-dasharray="8 10"/>
      </g>
      <!-- Dark Hoodie Silhouette -->
      <path d="M58,390 C62,238 106,120 180,116 C254,120 298,238 302,390 Z" fill="#2B2D42" stroke="{INK}" stroke-width="7"/>
      <path d="M98,256 C98,144 134,126 180,126 C226,126 262,144 262,256 C240,282 120,282 98,256 Z" fill="#11131F" stroke="{INK}" stroke-width="5"/>
      <!-- Glowing Neon-Green Reflected Glasses -->
      <rect x="118" y="182" width="54" height="32" rx="8" fill="#38B000" stroke="#9EF01A" stroke-width="4"/>
      <rect x="188" y="182" width="54" height="32" rx="8" fill="#38B000" stroke="#9EF01A" stroke-width="4"/>
      <line x1="172" y1="196" x2="188" y2="196" stroke="#9EF01A" stroke-width="5"/>
      <!-- Diagonal screen reflection gleam on glasses -->
      <line x1="128" y1="208" x2="148" y2="188" stroke="#D8F3DC" stroke-width="5" stroke-linecap="round"/>
      <line x1="198" y1="208" x2="218" y2="188" stroke="#D8F3DC" stroke-width="5" stroke-linecap="round"/>
      <!-- Smirk -->
      <path d="M158,242 Q180,254 204,238" fill="none" stroke="#9EF01A" stroke-width="5" stroke-linecap="round"/>
      <!-- Glowing Hacker Laptop -->
      <polygon points="58,396 86,294 274,294 302,396" fill="#1B4332" stroke="{INK}" stroke-width="7"/>
      <circle cx="180" cy="346" r="24" fill="#38B000" stroke="#9EF01A" stroke-width="5"/>
      <!-- Padlock unlocked symbol on laptop lid -->
      <rect x="168" y="344" width="24" height="18" rx="4" fill="#11131F"/>
      <path d="M172,344 L172,334 A8,8 0 0,1 188,334" fill="none" stroke="#11131F" stroke-width="4"/>
      <rect x="40" y="394" width="280" height="24" rx="8" fill="#495057" stroke="{INK}" stroke-width="6"/>
      {_sparkles([(56,192,15,"#9EF01A"),(308,196,17,"#00F5D4")])}
    ''', "05")

    # 06_prod_fire: Calm golden retriever in glasses & headset sipping coffee in flames
    cards["06_prod_fire"] = _wrap("#E76F51", "#F4A261", "#FFE66D", f'''
      <rect x="226" y="64" width="96" height="220" rx="10" fill="#2B2D42" stroke="{INK}" stroke-width="6"/>
      <rect x="242" y="88" width="64" height="18" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <rect x="242" y="118" width="64" height="18" rx="4" fill="#FFB703" stroke="{INK}" stroke-width="3"/>
      <rect x="242" y="148" width="64" height="18" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <path d="M18,320 Q28,175 72,222 Q86,108 140,185 Q176,82 224,176 Q278,104 304,205 Q344,162 346,320 Z" fill="#D62828" stroke="{INK}" stroke-width="6"/>
      <path d="M44,320 Q68,210 112,248 Q144,150 192,226 Q238,162 278,242 Q312,216 324,320 Z" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="155" cy="296" rx="58" ry="64" fill="#F4C067" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="98" cy="230" rx="22" ry="44" transform="rotate(14 98 230)" fill="#D99B43" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="212" cy="230" rx="22" ry="44" transform="rotate(-14 212 230)" fill="#D99B43" stroke="{INK}" stroke-width="6"/>
      <circle cx="155" cy="212" r="56" fill="#F4C067" stroke="{INK}" stroke-width="6"/>
      <path d="M98,205 A58,58 0 0,1 212,205" fill="none" stroke="#1D3557" stroke-width="10"/>
      <rect x="86" y="192" width="18" height="34" rx="7" fill="#2EC4B6" stroke="{INK}" stroke-width="4"/>
      <rect x="206" y="192" width="18" height="34" rx="7" fill="#2EC4B6" stroke="{INK}" stroke-width="4"/>
      <circle cx="134" cy="204" r="16" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <circle cx="176" cy="204" r="16" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <circle cx="134" cy="204" r="6" fill="{INK}"/>
      <circle cx="176" cy="204" r="6" fill="{INK}"/>
      <line x1="150" y1="204" x2="160" y2="204" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="155" cy="234" rx="28" ry="20" fill="#FFE6B8" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="155" cy="226" rx="11" ry="7" fill="{INK}"/>
      <path d="M138,242 Q155,254 172,242" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <rect x="24" y="346" width="312" height="114" rx="12" fill="#8D5524" stroke="{INK}" stroke-width="6"/>
      <rect x="206" y="294" width="54" height="58" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <path d="M260,308 C280,308 280,336 260,336" fill="none" stroke="{INK}" stroke-width="6"/>
      <path d="M222,282 Q216,262 228,252 M242,282 Q248,262 238,248" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/>
    ''', "06")

    # 07_bender: Cheeky shiny silver retro bending robot with antenna, visor eyes, cigar & gold crown/attitude!
    cards["07_bender"] = _wrap("#2B2D42", "#4A4E69", "#FFB703", f'''
      <!-- Cigar smoke clouds -->
      <g fill="{CREAM}" opacity="0.72" stroke="{INK}" stroke-width="3">
        <circle cx="288" cy="212" r="18"/>
        <circle cx="308" cy="184" r="24"/>
        <circle cx="292" cy="148" r="22"/>
      </g>
      <!-- Antenna -->
      <line x1="180" y1="54" x2="180" y2="112" stroke="{INK}" stroke-width="8"/>
      <circle cx="180" cy="48" r="14" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <!-- Shiny Cylindrical Metal Head -->
      <path d="M116,154 A64,54 0 0,1 244,154 L244,284 L116,284 Z" fill="#ADB5BD" stroke="{INK}" stroke-width="7"/>
      <rect x="128" y="138" width="22" height="140" fill="#DEE2E6" opacity="0.7"/>
      <!-- Classic Recessed Visor + Square-Pupil Yellow Eyes (squinting attitude!) -->
      <rect x="104" y="168" width="152" height="58" rx="28" fill="#1B1624" stroke="{INK}" stroke-width="6"/>
      <circle cx="148" cy="197" r="24" fill="#FFF3B0" stroke="{INK}" stroke-width="4"/>
      <circle cx="212" cy="197" r="24" fill="#FFF3B0" stroke="{INK}" stroke-width="4"/>
      <!-- Half-lidded smug eyelids -->
      <rect x="122" y="170" width="52" height="18" fill="#ADB5BD" stroke="{INK}" stroke-width="3"/>
      <rect x="186" y="170" width="52" height="18" fill="#ADB5BD" stroke="{INK}" stroke-width="3"/>
      <rect x="142" y="192" width="12" height="12" fill="{INK}"/>
      <rect x="206" y="192" width="12" height="12" fill="{INK}"/>
      <!-- Metallic Grate Teeth Smile -->
      <rect x="132" y="236" width="96" height="34" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <g stroke="{INK}" stroke-width="3">
        <line x1="156" y1="236" x2="156" y2="270"/>
        <line x1="180" y1="236" x2="180" y2="270"/>
        <line x1="204" y1="236" x2="204" y2="270"/>
        <line x1="132" y1="253" x2="228" y2="253"/>
      </g>
      <!-- Classic Cigar tilted out of mouth -->
      <g transform="rotate(-12 246 254)">
        <rect x="214" y="246" width="66" height="16" rx="6" fill="#8D5524" stroke="{INK}" stroke-width="4"/>
        <rect x="272" y="246" width="12" height="16" rx="3" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      </g>
      <!-- Metal Torso + Chest Door -->
      <path d="M98,284 L262,284 L244,442 L116,442 Z" fill="#8D99AE" stroke="{INK}" stroke-width="7"/>
      <rect x="128" y="308" width="104" height="106" rx="10" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <circle cx="216" cy="362" r="9" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <!-- Shiny metal arms on hips -->
      <path d="M104,312 C56,334 56,386 112,402" fill="none" stroke="#ADB5BD" stroke-width="22" stroke-linecap="round"/>
      <path d="M104,312 C56,334 56,386 112,402" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M256,312 C304,334 304,386 248,402" fill="none" stroke="#ADB5BD" stroke-width="22" stroke-linecap="round"/>
      <path d="M256,312 C304,334 304,386 248,402" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      {_sparkles([(58,108,16,"#FFB703"),(62,256,14,"#FFE66D")])}
    ''', "07")

    # 10_the_spreadsheet: Sacred glowing green spreadsheet monolith floating in golden clouds
    cards["10_the_spreadsheet"] = _wrap("#1B4332", "#40916C", "#FFE66D", f'''
      <circle cx="180" cy="206" r="130" fill="#FFB703" opacity="0.28"/>
      <rect x="86" y="66" width="188" height="252" rx="16" fill="#2D6A4F" stroke="{INK}" stroke-width="7"/>
      <rect x="102" y="84" width="156" height="216" rx="8" fill="#D8F3DC" stroke="{INK}" stroke-width="5"/>
      <rect x="102" y="84" width="156" height="36" rx="6" fill="#38B000" stroke="{INK}" stroke-width="4"/>
      <g stroke="#2D6A4F" stroke-width="3">
        <line x1="154" y1="84" x2="154" y2="300"/>
        <line x1="206" y1="84" x2="206" y2="300"/>
        <line x1="102" y1="156" x2="258" y2="156"/>
        <line x1="102" y1="192" x2="258" y2="192"/>
        <line x1="102" y1="228" x2="258" y2="228"/>
        <line x1="102" y1="264" x2="258" y2="264"/>
      </g>
      <rect x="154" y="156" width="52" height="36" fill="#FFB703" opacity="0.85" stroke="{INK}" stroke-width="4"/>
      <g fill="{CREAM}" stroke="{INK}" stroke-width="5">
        <circle cx="68" cy="368" r="38"/>
        <circle cx="118" cy="358" r="44"/>
        <circle cx="180" cy="368" r="46"/>
        <circle cx="242" cy="358" r="44"/>
        <circle cx="294" cy="368" r="38"/>
        <rect x="44" y="370" width="272" height="44" stroke="none"/>
      </g>
      <circle cx="122" cy="414" r="14" fill="{INK}"/>
      <path d="M104,462 Q122,424 140,462 Z" fill="{INK}"/>
      <circle cx="238" cy="414" r="14" fill="{INK}"/>
      <path d="M220,462 Q238,424 256,462 Z" fill="{INK}"/>
      {_sparkles([(50,114,16,"#FFE66D"),(312,134,18,"#FFE66D"),(62,270,13,"#D8F3DC"),(304,264,14,"#FFB703")])}
    ''', "10")

    # 11_1_on_1: Dramatic tabletop standoff — nervous sweating dev across from cool manager over calendar invite!
    cards["11_1_on_1"] = _wrap("#9E2A2B", "#E76F51", "#FFE66D", f'''
      <!-- Dramatic Spotlight & Calendar Pop-up Top -->
      <rect x="122" y="42" width="116" height="92" rx="14" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="122" y="42" width="116" height="28" rx="10" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <circle cx="152" cy="42" r="7" fill="{INK}"/>
      <circle cx="208" cy="42" r="7" fill="{INK}"/>
      <!-- Big Exclamation in Calendar -->
      <rect x="174" y="80" width="12" height="26" rx="5" fill="#D62828"/>
      <circle cx="180" cy="118" r="6" fill="#D62828"/>
      <!-- Tension Lightning bolt between two people -->
      <polygon points="184,158 166,204 184,204 170,248 202,192 184,192" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <!-- Left: Sweating Nervous Dev -->
      <ellipse cx="92" cy="342" rx="56" ry="52" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <circle cx="92" cy="242" r="46" fill="#F4C095" stroke="{INK}" stroke-width="6"/>
      <path d="M48,232 C54,186 132,188 136,232 C114,210 72,210 48,232 Z" fill="#2B2D42" stroke="{INK}" stroke-width="4"/>
      <circle cx="78" cy="238" r="9" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="80" cy="238" r="4" fill="{INK}"/>
      <circle cx="108" cy="238" r="9" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="110" cy="238" r="4" fill="{INK}"/>
      <polyline points="74,264 84,258 94,266 104,258 112,264" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <!-- Giant sweat drop -->
      <path d="M44,212 Q56,232 44,242 Q32,232 44,212 Z" fill="#48CAE4" stroke="{INK}" stroke-width="4"/>
      <!-- Right: Calm Cool Manager with clipboard -->
      <ellipse cx="268" cy="342" rx="56" ry="52" fill="#1D3557" stroke="{INK}" stroke-width="6"/>
      <circle cx="268" cy="242" r="46" fill="#E8B088" stroke="{INK}" stroke-width="6"/>
      <path d="M222,226 C228,184 308,184 314,226 Z" fill="#1B1624" stroke="{INK}" stroke-width="4"/>
      <rect x="236" y="226" width="28" height="16" rx="4" fill="#1B1624" stroke="#FFB703" stroke-width="3"/>
      <rect x="272" y="226" width="28" height="16" rx="4" fill="#1B1624" stroke="#FFB703" stroke-width="3"/>
      <path d="M254,262 Q268,270 282,260" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <!-- Meeting Table + Two Coffee Mugs -->
      <rect x="22" y="366" width="316" height="86" rx="14" fill="#6D4C3D" stroke="{INK}" stroke-width="6"/>
      <rect x="86" y="330" width="34" height="38" rx="6" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <rect x="238" y="330" width="34" height="38" rx="6" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(48,96,15,"#FFE66D"),(310,96,15,"#FFE66D")])}
    ''', "11")

    # 12_the_cloud: Fluffy crowned cloud with sunglasses raining gold coins & lightning
    cards["12_the_cloud"] = _wrap("#0077B6", "#00B4D8", "#90E0EF", f'''
      <polygon points="132,126 144,68 180,104 216,68 228,126" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <circle cx="144" cy="66" r="8" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="216" cy="66" r="8" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <g fill="{CREAM}" stroke="{INK}" stroke-width="6">
        <circle cx="96" cy="212" r="56"/>
        <circle cx="152" cy="166" r="64"/>
        <circle cx="222" cy="176" r="58"/>
        <circle cx="268" cy="218" r="50"/>
        <rect x="92" y="210" width="176" height="58" stroke="none"/>
      </g>
      <line x1="88" y1="268" x2="274" y2="268" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <rect x="114" y="182" width="56" height="32" rx="8" fill="#141414" stroke="#FFB703" stroke-width="4"/>
      <rect x="190" y="182" width="56" height="32" rx="8" fill="#141414" stroke="#FFB703" stroke-width="4"/>
      <line x1="170" y1="194" x2="190" y2="194" stroke="#FFB703" stroke-width="5"/>
      <path d="M156,232 Q180,250 204,232" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <polygon points="108,292 90,342 114,342 100,394 140,328 116,328" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <polygon points="244,292 226,342 250,342 236,394 276,328 252,328" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <circle cx="180" cy="322" r="22" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="180" cy="322" r="12" fill="#FFE66D" stroke="{INK}" stroke-width="3"/>
      <circle cx="152" cy="396" r="18" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="208" cy="414" r="18" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="72" cy="416" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <circle cx="292" cy="408" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
    ''', "12")

    # 15_digital_diva: Glamorous retro pop-art icon glowing inside a bright ring-light halo with crown, shades & smartphone!
    cards["15_digital_diva"] = _wrap("#D81159", "#FF5D8F", "#FFE66D", f'''
      <!-- Glowing Ring Light Halo Behind Head -->
      <circle cx="180" cy="204" r="124" fill="none" stroke="{CREAM}" stroke-width="24" opacity="0.92"/>
      <circle cx="180" cy="204" r="136" fill="none" stroke="{INK}" stroke-width="5"/>
      <circle cx="180" cy="204" r="112" fill="none" stroke="{INK}" stroke-width="5"/>
      <!-- Glamorous voluminous hair -->
      <ellipse cx="180" cy="224" rx="88" ry="96" fill="#2B143D" stroke="{INK}" stroke-width="6"/>
      <!-- Golden Tiara Crown -->
      <polygon points="134,132 146,84 180,114 214,84 226,132" fill="#FFB703" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <circle cx="180" cy="112" r="9" fill="#00F5D4" stroke="{INK}" stroke-width="3"/>
      <!-- Diva Face -->
      <ellipse cx="180" cy="212" rx="62" ry="68" fill="#F2B88C" stroke="{INK}" stroke-width="6"/>
      <!-- Iconic Cat-Eye Star Sunglasses -->
      <polygon points="110,188 172,196 164,228 118,224" fill="#9B5DE5" stroke="#FFE66D" stroke-width="5" stroke-linejoin="round"/>
      <polygon points="250,188 188,196 196,228 242,224" fill="#9B5DE5" stroke="#FFE66D" stroke-width="5" stroke-linejoin="round"/>
      <line x1="170" y1="204" x2="190" y2="204" stroke="#FFE66D" stroke-width="5"/>
      <!-- Bold Crimson Glam Lips -->
      <path d="M158,248 Q180,264 202,248 Q180,240 158,248 Z" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <!-- Gold Hoop Earrings -->
      <circle cx="114" cy="236" r="18" fill="none" stroke="#FFB703" stroke-width="7"/>
      <circle cx="246" cy="236" r="18" fill="none" stroke="#FFB703" stroke-width="7"/>
      <!-- Glam shoulders + sparkling smartphone -->
      <path d="M84,442 C92,324 268,324 276,442 Z" fill="#00B4D8" stroke="{INK}" stroke-width="6"/>
      <rect x="242" y="304" width="64" height="106" rx="14" fill="#FFB703" stroke="{INK}" stroke-width="6" transform="rotate(14 274 357)"/>
      <circle cx="268" cy="332" r="10" fill="{INK}"/>
      {_sparkles([(48,84,20,"#FFE66D"),(314,92,22,"#00F5D4"),(54,360,18,"#FFF4DC"),(308,262,16,"#FFE66D")])}
    ''', "15")

    # 16_pinata: Iconic festive Mexican 7-point star piñata bursting with colorful ribbons, candy & confetti!
    cards["16_pinata"] = _wrap("#7209B7", "#3A0CA3", "#FF5D8F", f'''
      <!-- Hanging Rope -->
      <line x1="180" y1="0" x2="180" y2="96" stroke="#DDA15E" stroke-width="8"/>
      <!-- 6 Radiant Striped Cones of Traditional Mexican Star Piñata -->
      <polygon points="180,54 152,158 208,158" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <polygon points="62,134 152,166 130,220" fill="#00F5D4" stroke="{INK}" stroke-width="6"/>
      <polygon points="298,134 208,166 230,220" fill="#FF006E" stroke="{INK}" stroke-width="6"/>
      <polygon points="56,288 134,232 158,284" fill="#38B000" stroke="{INK}" stroke-width="6"/>
      <polygon points="304,288 226,232 202,284" fill="#00BBF9" stroke="{INK}" stroke-width="6"/>
      <polygon points="180,378 148,274 212,274" fill="#E63946" stroke="{INK}" stroke-width="6"/>
      <!-- Flowing Crepe Paper Streamers off tips -->
      <path d="M56,288 Q36,336 52,374 M304,288 Q324,336 308,374 M180,378 Q166,422 184,458 M180,378 Q202,418 192,452" fill="none" stroke="#FFE66D" stroke-width="8" stroke-linecap="round"/>
      <!-- Round Center Body with Vibrant Tissue Stripes -->
      <circle cx="180" cy="220" r="82" fill="#FF5D8F" stroke="{INK}" stroke-width="7"/>
      <path d="M104,196 Q180,214 256,196" fill="none" stroke="#FFB703" stroke-width="18"/>
      <path d="M102,226 Q180,244 258,226" fill="none" stroke="#00F5D4" stroke-width="18"/>
      <path d="M112,256 Q180,272 248,256" fill="none" stroke="#FFE66D" stroke-width="16"/>
      <circle cx="180" cy="220" r="82" fill="none" stroke="{INK}" stroke-width="7"/>
      <!-- Falling wrapped candies & confetti -->
      <g stroke="{INK}" stroke-width="4">
        <ellipse cx="98" cy="404" rx="22" ry="13" fill="#00F5D4" transform="rotate(-18 98 404)"/>
        <ellipse cx="262" cy="408" rx="22" ry="13" fill="#FFB703" transform="rotate(20 262 408)"/>
        <circle cx="138" cy="436" r="11" fill="#FF006E"/>
        <circle cx="228" cy="440" r="11" fill="#38B000"/>
      </g>
      {_sparkles([(54,76,18,"#FFE66D"),(308,82,18,"#00F5D4"),(76,348,14,"#FFF4DC"),(290,348,15,"#FFE66D")])}
    ''', "16")

    # 17_el_chisme: Two mischievous raccoons whispering behind laptops with steaming tea cups
    cards["17_el_chisme"] = _wrap("#D81159", "#FF5D8F", "#FFE66D", f'''
      <circle cx="180" cy="112" r="46" fill="#FFE66D" stroke="{INK}" stroke-width="5"/>
      <circle cx="164" cy="112" r="7" fill="{INK}"/>
      <circle cx="180" cy="112" r="7" fill="{INK}"/>
      <circle cx="196" cy="112" r="7" fill="{INK}"/>
      <polygon points="64,192 54,152 94,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <polygon points="148,192 158,152 118,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="106" cy="224" rx="58" ry="48" fill="#B8C0CC" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="86" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <ellipse cx="128" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <circle cx="92" cy="218" r="8" fill="#FFF"/><circle cx="95" cy="218" r="4" fill="{INK}"/>
      <circle cx="132" cy="218" r="8" fill="#FFF"/><circle cx="135" cy="218" r="4" fill="{INK}"/>
      <polygon points="212,192 202,152 242,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <polygon points="296,192 306,152 266,174" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="254" cy="224" rx="58" ry="48" fill="#B8C0CC" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="232" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <ellipse cx="274" cy="220" rx="22" ry="15" fill="#2B2D42"/>
      <circle cx="228" cy="218" r="8" fill="#FFF"/><circle cx="225" cy="218" r="4" fill="{INK}"/>
      <circle cx="268" cy="218" r="8" fill="#FFF"/><circle cx="265" cy="218" r="4" fill="{INK}"/>
      <polygon points="34,358 54,268 172,268 162,358" fill="#2EC4B6" stroke="{INK}" stroke-width="6"/>
      <polygon points="198,358 188,268 306,268 326,358" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <path d="M58,366 L122,366 L112,418 L68,418 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <path d="M238,366 L302,366 L292,418 L248,418 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="90" cy="422" rx="44" ry="10" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="270" cy="422" rx="44" ry="10" fill="#90E0EF" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(50,82,15,"#FFE66D"),(312,86,16,"#90E0EF")])}
    ''', "17")

    # 18_side_quest: RPG adventurer straying off main road toward giant golden exclamation mark
    cards["18_side_quest"] = _wrap("#1B4332", "#2D6A4F", "#95D5B2", f'''
      <polygon points="16,480 96,480 144,240 112,240" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <path d="M108,480 C150,390 250,375 266,274" fill="none" stroke="#FFB703" stroke-width="34" stroke-linecap="round"/>
      <path d="M108,480 C150,390 250,375 266,274" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="10 10"/>
      <rect x="242" y="54" width="44" height="122" rx="22" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <circle cx="264" cy="212" r="24" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <circle cx="154" cy="256" r="34" fill="#F4C095" stroke="{INK}" stroke-width="6"/>
      <path d="M122,250 C124,210 186,210 190,248 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <rect x="92" y="294" width="44" height="72" rx="14" fill="#BC4749" stroke="{INK}" stroke-width="5"/>
      <rect x="122" y="290" width="66" height="84" rx="18" fill="#00B4D8" stroke="{INK}" stroke-width="6"/>
      <line x1="142" y1="374" x2="124" y2="438" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
      <line x1="170" y1="374" x2="200" y2="434" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
      <line x1="194" y1="318" x2="246" y2="262" stroke="#90E0EF" stroke-width="14" stroke-linecap="round"/>
      <line x1="194" y1="318" x2="246" y2="262" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      {_sparkles([(196,86,16,"#FFE66D"),(318,128,17,"#FFE66D"),(64,158,14,"#95D5B2")])}
    ''', "18")

    # 21_luchador: Heroic masked Mexican Luchador in bold turquoise/crimson/gold mask & billowing cape!
    cards["21_luchador"] = _wrap("#C1121F", "#E63946", "#FFB703", f'''
      <!-- Billowing Royal Gold Cape -->
      <path d="M68,268 L26,456 L334,456 L292,268 Z" fill="#FFB703" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
      <!-- Flexing Heroic Shoulders & Arms -->
      <path d="M74,316 C38,292 38,216 74,198 C98,212 96,262 114,274" fill="#E8A87C" stroke="{INK}" stroke-width="6"/>
      <path d="M286,316 C322,292 322,216 286,198 C262,212 264,262 246,274" fill="#E8A87C" stroke="{INK}" stroke-width="6"/>
      <!-- Broad Chest + Championship Belt -->
      <path d="M100,262 L260,262 L242,438 L118,438 Z" fill="#E8A87C" stroke="{INK}" stroke-width="6"/>
      <rect x="114" y="384" width="132" height="44" rx="10" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="180" cy="406" rx="34" ry="22" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Iconic Lucha Libre Mask -->
      <ellipse cx="180" cy="176" rx="76" ry="92" fill="#00B4D8" stroke="{INK}" stroke-width="7"/>
      <!-- Gold Eagle/Flame Mask Trim -->
      <polygon points="180,86 154,144 122,126 144,174 180,152 216,174 238,126 206,144" fill="#FFB703" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Red Eye Patches + Fierce Determined Eyes -->
      <ellipse cx="148" cy="178" rx="26" ry="18" fill="#D62828" stroke="#FFB703" stroke-width="4"/>
      <ellipse cx="212" cy="178" rx="26" ry="18" fill="#D62828" stroke="#FFB703" stroke-width="4"/>
      <ellipse cx="148" cy="178" rx="15" ry="9" fill="#FFF" stroke="{INK}" stroke-width="3"/>
      <circle cx="148" cy="178" r="5" fill="{INK}"/>
      <ellipse cx="212" cy="178" rx="15" ry="9" fill="#FFF" stroke="{INK}" stroke-width="3"/>
      <circle cx="212" cy="178" r="5" fill="{INK}"/>
      <!-- Chin opening + Confident Hero Grin -->
      <ellipse cx="180" cy="232" rx="34" ry="24" fill="#E8A87C" stroke="#FFB703" stroke-width="4"/>
      <path d="M158,230 Q180,248 202,230 Z" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(52,86,18,"#FFE66D"),(308,86,18,"#FFE66D"),(64,414,14,"#FFF4DC"),(298,414,14,"#FFF4DC")])}
    ''', "21")

    # 22_the_wifi: Hand holding laptop desperately skyward chasing 1 flickering bar in stormy clouds
    cards["22_the_wifi"] = _wrap("#1D3557", "#0B132B", "#48CAE4", f'''
      <g fill="#457B9D" stroke="{INK}" stroke-width="5">
        <circle cx="88" cy="96" r="46"/>
        <circle cx="152" cy="84" r="54"/>
        <circle cx="222" cy="88" r="50"/>
        <circle cx="278" cy="102" r="40"/>
      </g>
      <path d="M98,176 A114,114 0 0,1 262,176" fill="none" stroke="#90E0EF" stroke-width="12" stroke-linecap="round" stroke-dasharray="18 14" opacity="0.38"/>
      <path d="M126,214 A76,76 0 0,1 234,214" fill="none" stroke="#48CAE4" stroke-width="12" stroke-linecap="round" stroke-dasharray="14 12" opacity="0.62"/>
      <path d="M154,250 A40,40 0 0,1 206,250" fill="none" stroke="#00F5D4" stroke-width="12" stroke-linecap="round"/>
      <circle cx="180" cy="276" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <polygon points="82,354 106,304 254,304 278,354" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="116" y="314" width="128" height="32" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <rect x="74" y="354" width="212" height="18" rx="6" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <path d="M126,480 L132,372" stroke="#F4C095" stroke-width="26" stroke-linecap="round"/>
      <path d="M126,480 L132,372" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <path d="M234,480 L228,372" stroke="#F4C095" stroke-width="26" stroke-linecap="round"/>
      <path d="M234,480 L228,372" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      {_sparkles([(56,220,14,"#FFE66D"),(308,214,16,"#00F5D4")])}
    ''', "22")

    # 23_brain_rot: Hypnotized pink cartoon brain with headphones in psychedelic spiral
    cards["23_brain_rot"] = _wrap("#7209B7", "#F72585", "#4CC9F0", f'''
      <circle cx="180" cy="228" r="150" fill="none" stroke="#4CC9F0" stroke-width="14" stroke-dasharray="28 16"/>
      <circle cx="180" cy="228" r="118" fill="none" stroke="#FFE66D" stroke-width="10" stroke-dasharray="20 14"/>
      <path d="M88,218 A92,92 0 0,1 272,218" fill="none" stroke="#00F5D4" stroke-width="14"/>
      <rect x="66" y="196" width="28" height="62" rx="12" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="266" y="196" width="28" height="62" rx="12" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <g fill="#FF8FA3" stroke="{INK}" stroke-width="6">
        <circle cx="136" cy="212" r="54"/>
        <circle cx="224" cy="212" r="54"/>
        <circle cx="180" cy="176" r="52"/>
        <ellipse cx="180" cy="252" rx="78" ry="48"/>
      </g>
      <circle cx="148" cy="228" r="24" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <circle cx="148" cy="228" r="14" fill="none" stroke="#F72585" stroke-width="5"/>
      <circle cx="148" cy="228" r="5" fill="{INK}"/>
      <circle cx="212" cy="228" r="24" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <circle cx="212" cy="228" r="14" fill="none" stroke="#4CC9F0" stroke-width="5"/>
      <circle cx="212" cy="228" r="5" fill="{INK}"/>
      <path d="M164,268 Q180,284 196,268" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <circle cx="72" cy="368" r="24" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <circle cx="62" cy="348" r="9" fill="#38B000" stroke="{INK}" stroke-width="4"/>
      <circle cx="82" cy="348" r="9" fill="#38B000" stroke="{INK}" stroke-width="4"/>
      <path d="M284,360 C272,340 248,354 260,374 L284,398 L308,374 C320,354 296,340 284,360 Z" fill="#FF4D6D" stroke="{INK}" stroke-width="5"/>
      {_sparkles([(72,82,16,"#FFE66D"),(294,88,18,"#00F5D4"),(180,398,18,"#FFE66D")])}
    ''', "23")

    # 24_the_burnout: Pastel candle tilted burning wildly at BOTH ends + low-battery icon
    cards["24_the_burnout"] = _wrap("#2B2D42", "#590D22", "#FF758F", f'''
      <rect x="118" y="54" width="114" height="52" rx="10" fill="#1D2038" stroke="{CREAM}" stroke-width="5"/>
      <rect x="232" y="68" width="14" height="24" rx="4" fill="{CREAM}"/>
      <rect x="128" y="64" width="22" height="32" rx="4" fill="#E63946"/>
      <g transform="rotate(-24 180 278)">
        <path d="M52,278 Q12,248 22,278 Q12,308 52,278 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="42" cy="278" rx="16" ry="11" fill="#FFE66D"/>
        <path d="M308,278 Q348,248 338,278 Q348,308 308,278 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="318" cy="278" rx="16" ry="11" fill="#FFE66D"/>
        <line x1="52" y1="278" x2="72" y2="278" stroke="{INK}" stroke-width="6"/>
        <line x1="288" y1="278" x2="308" y2="278" stroke="{INK}" stroke-width="6"/>
        <rect x="70" y="242" width="220" height="72" rx="14" fill="#FFF4DC" stroke="{INK}" stroke-width="6"/>
        <path d="M96,314 Q104,352 118,314 M222,314 Q234,358 248,314" fill="#FFF4DC" stroke="{INK}" stroke-width="5"/>
      </g>
      <rect x="28" y="388" width="304" height="68" rx="12" fill="#8D5524" stroke="{INK}" stroke-width="6"/>
      {_sparkles([(58,156,16,"#FFB703"),(302,152,16,"#FF758F")])}
    ''', "24")

    # 27_axolotl: Adorable smiling pink Mexican Axolotl with fluffy coral gills floating in turquoise Xochimilco waters!
    cards["27_axolotl"] = _wrap("#0077B6", "#00B4D8", "#90E0EF", f'''
      <!-- Underwater bubbles & lotus/lily fronds -->
      <path d="M24,480 Q46,380 86,348 M336,480 Q314,380 274,348" fill="none" stroke="#2EC4B6" stroke-width="18" stroke-linecap="round"/>
      <circle cx="72" cy="112" r="14" fill="#CAF0F8" opacity="0.65" stroke="{INK}" stroke-width="3"/>
      <circle cx="294" cy="96" r="18" fill="#CAF0F8" opacity="0.65" stroke="{INK}" stroke-width="3"/>
      <circle cx="272" cy="144" r="10" fill="#CAF0F8" opacity="0.65" stroke="{INK}" stroke-width="3"/>
      <!-- Curving Pink Tail Fin -->
      <path d="M180,356 C248,376 286,426 244,448 C196,466 138,426 146,368 Z" fill="#FF8FA3" stroke="{INK}" stroke-width="6"/>
      <!-- Fluffy Frilly Coral Gill Fronds (Left 3 + Right 3) -->
      <g fill="#FF4D6D" stroke="{INK}" stroke-width="5">
        <ellipse cx="78" cy="164" rx="44" ry="18" transform="rotate(24 78 164)"/>
        <ellipse cx="64" cy="204" rx="46" ry="18" transform="rotate(4 64 204)"/>
        <ellipse cx="78" cy="244" rx="42" ry="17" transform="rotate(-20 78 244)"/>
        <ellipse cx="282" cy="164" rx="44" ry="18" transform="rotate(-24 282 164)"/>
        <ellipse cx="296" cy="204" rx="46" ry="18" transform="rotate(-4 296 204)"/>
        <ellipse cx="282" cy="244" rx="42" ry="17" transform="rotate(20 282 244)"/>
      </g>
      <!-- Chubby Cute Body & Little Paws -->
      <ellipse cx="180" cy="336" rx="64" ry="72" fill="#FFB3C6" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="116" cy="326" rx="22" ry="14" transform="rotate(-24 116 326)" fill="#FFB3C6" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="244" cy="326" rx="22" ry="14" transform="rotate(24 244 326)" fill="#FFB3C6" stroke="{INK}" stroke-width="5"/>
      <!-- Big Round Happy Axolotl Head -->
      <ellipse cx="180" cy="212" rx="86" ry="74" fill="#FFC2D1" stroke="{INK}" stroke-width="7"/>
      <!-- Rosy Cheeks -->
      <ellipse cx="122" cy="228" rx="16" ry="10" fill="#FF758F" opacity="0.65"/>
      <ellipse cx="238" cy="228" rx="16" ry="10" fill="#FF758F" opacity="0.65"/>
      <!-- Sparkling Sweet Eyes -->
      <circle cx="144" cy="202" r="15" fill="{INK}"/>
      <circle cx="139" cy="197" r="5" fill="#FFF"/>
      <circle cx="216" cy="202" r="15" fill="{INK}"/>
      <circle cx="211" cy="197" r="5" fill="#FFF"/>
      <!-- Iconic Wide Serene Axolotl Smile -->
      <path d="M148,236 Q180,260 212,236" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <!-- Tiny Lotus Flower Crown -->
      <path d="M156,140 Q180,104 204,140 Z" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(56,312,16,"#FFE66D"),(306,318,16,"#FFE66D"),(180,78,18,"#FFF4DC")])}
    ''', "27")

    # 28_the_empanada: Crispy golden crescent Colombian empanada + green ají bowl + lime
    cards["28_the_empanada"] = _wrap("#C1121F", "#E63946", "#FFB703", f'''
      <ellipse cx="180" cy="316" rx="148" ry="86" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="316" rx="122" ry="64" fill="#90E0EF" stroke="#0077B6" stroke-width="5" stroke-dasharray="12 8"/>
      <path d="M58,286 C64,148 296,148 302,286 C260,334 100,334 58,286 Z" fill="#F4A261" stroke="{INK}" stroke-width="7"/>
      <path d="M74,274 C82,168 278,168 286,274 C244,310 116,310 74,274 Z" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <path d="M64,284 Q96,304 128,308 Q180,318 232,308 Q264,304 296,284" fill="none" stroke="#B5651D" stroke-width="10" stroke-dasharray="14 8" stroke-linecap="round"/>
      <path d="M66,356 L166,356 L152,418 L80,418 Z" fill="#D62828" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="116" cy="356" rx="50" ry="18" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <circle cx="102" cy="354" r="6" fill="#E63946"/>
      <circle cx="132" cy="358" r="5" fill="#FFE66D"/>
      <path d="M204,382 A54,54 0 0,0 302,382 Z" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <path d="M214,382 A44,44 0 0,0 292,382 Z" fill="#9EF01A" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(62,102,18,"#FFE66D"),(298,108,20,"#FFF4DC"),(180,82,15,"#FFE66D")])}
    ''', "28")

    # 29_mariachi: Vibrant Mexican Mariachi — embroidered gold/black charro sombrero, golden trumpet, guitar & music!
    cards["29_mariachi"] = _wrap("#9E2A2B", "#D62828", "#FFB703", f'''
      <!-- Musical Notes Bursting -->
      <g fill="#FFE66D" stroke="{INK}" stroke-width="4">
        <circle cx="64" cy="108" r="14"/><rect x="74" y="54" width="8" height="54"/>
        <circle cx="294" cy="104" r="14"/><rect x="304" y="50" width="8" height="54"/>
      </g>
      <!-- Embroidered Black & Gold Charro Sombrero -->
      <ellipse cx="180" cy="176" rx="146" ry="50" fill="#1B1624" stroke="#FFB703" stroke-width="7"/>
      <ellipse cx="180" cy="176" rx="124" ry="36" fill="none" stroke="#FFB703" stroke-width="6" stroke-dasharray="12 10"/>
      <path d="M114,164 C118,86 242,86 246,164 Z" fill="#1B1624" stroke="#FFB703" stroke-width="6"/>
      <path d="M126,154 Q180,170 234,154" fill="none" stroke="#E63946" stroke-width="10"/>
      <!-- Crossed Golden Trumpet -->
      <g transform="rotate(-26 180 318)">
        <rect x="66" y="308" width="184" height="18" rx="6" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
        <polygon points="244,308 294,274 294,358 244,326" fill="#FFE66D" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
        <rect x="140" y="290" width="10" height="22" fill="#FFF4DC" stroke="{INK}" stroke-width="3"/>
        <rect x="158" y="290" width="10" height="22" fill="#FFF4DC" stroke="{INK}" stroke-width="3"/>
        <rect x="176" y="290" width="10" height="22" fill="#FFF4DC" stroke="{INK}" stroke-width="3"/>
      </g>
      <!-- Rich Warm Mariachi Guitar / Vihuela -->
      <g transform="rotate(24 180 318)">
        <rect x="168" y="182" width="24" height="126" rx="5" fill="#6D4C3D" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="180" cy="316" rx="52" ry="44" fill="#F4A261" stroke="{INK}" stroke-width="6"/>
        <ellipse cx="180" cy="374" rx="64" ry="52" fill="#E76F51" stroke="{INK}" stroke-width="6"/>
        <circle cx="180" cy="322" r="22" fill="#1B1624" stroke="#FFB703" stroke-width="4"/>
        <rect x="152" y="376" width="56" height="12" rx="4" fill="#1B1624"/>
      </g>
      <!-- Festive Red Charro Bowtie -->
      <polygon points="180,224 146,204 146,244" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <polygon points="180,224 214,204 214,244" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <circle cx="180" cy="224" r="10" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(52,258,15,"#FFE66D"),(310,254,16,"#FFE66D")])}
    ''', "29")

    # 30_bandeja_paisa: Mythical overflowing Colombian platter feast!
    cards["30_bandeja_paisa"] = _wrap("#E76F51", "#F4A261", "#FFE66D", f'''
      <ellipse cx="180" cy="256" rx="154" ry="158" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="180" cy="256" rx="134" ry="138" fill="#2A9D8F" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="136" cy="186" rx="58" ry="44" fill="#FFFDF7" stroke="{INK}" stroke-width="5"/>
      <circle cx="232" cy="188" r="46" fill="#7F1D1D" stroke="{INK}" stroke-width="5"/>
      <circle cx="222" cy="180" r="7" fill="#B91C1C"/><circle cx="242" cy="196" r="7" fill="#B91C1C"/>
      <circle cx="106" cy="282" r="44" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="130" y="318" width="136" height="38" rx="14" fill="#B5651D" stroke="{INK}" stroke-width="5" transform="rotate(-8 198 337)"/>
      <ellipse cx="256" cy="276" rx="26" ry="50" fill="#FB8500" stroke="{INK}" stroke-width="5" transform="rotate(20 256 276)"/>
      <ellipse cx="104" cy="218" rx="26" ry="42" fill="#38B000" stroke="{INK}" stroke-width="5" transform="rotate(-24 104 218)"/>
      <ellipse cx="106" cy="222" rx="16" ry="26" fill="#9EF01A"/>
      <path d="M138,242 C136,204 218,200 226,242 C232,276 196,294 166,284 C140,280 136,262 138,242 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <circle cx="182" cy="246" r="22" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(48,74,18,"#FFE66D"),(314,82,18,"#FFE66D"),(54,424,15,"#FFF4DC"),(308,420,16,"#90E0EF")])}
    ''', "30")

    # 33_elote: Iconic Mexican street Elote on a stick slathered in crema, cotija cheese, spicy red Tajín & lime wedge!
    cards["33_elote"] = _wrap("#0096C7", "#2A9D8F", "#FFE66D", f'''
      <!-- Wooden Elote Stick -->
      <rect x="168" y="346" width="24" height="106" rx="8" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <!-- Husk leaves peeled back -->
      <path d="M148,358 C92,354 68,298 92,262 C112,298 134,322 162,334 Z" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      <path d="M212,358 C268,354 292,298 268,262 C248,298 226,322 198,334 Z" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      <!-- Plump Golden Roasted Corn Cob -->
      <rect x="116" y="76" width="128" height="278" rx="60" fill="#FFB703" stroke="{INK}" stroke-width="7"/>
      <!-- Kernel Texture Grid -->
      <g stroke="#E07A00" stroke-width="3" opacity="0.7">
        <line x1="146" y1="90" x2="146" y2="342"/>
        <line x1="180" y1="80" x2="180" y2="348"/>
        <line x1="214" y1="90" x2="214" y2="342"/>
        <line x1="120" y1="134" x2="240" y2="134"/>
        <line x1="118" y1="172" x2="242" y2="172"/>
        <line x1="118" y1="210" x2="242" y2="210"/>
        <line x1="118" y1="248" x2="242" y2="248"/>
        <line x1="120" y1="286" x2="240" y2="286"/>
      </g>
      <!-- Generous Dripping White Crema & Crumbled Cotija Cheese -->
      <path d="M118,154 C118,92 242,92 242,154 C244,210 228,262 214,232 C200,264 186,282 174,242 C158,278 134,264 132,220 C120,238 116,192 118,154 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <!-- Red Chili Powder / Tajín Dusting & Salsa Drizzle -->
      <g fill="#D62828">
        <circle cx="152" cy="142" r="5"/><circle cx="182" cy="126" r="6"/><circle cx="208" cy="148" r="5"/>
        <circle cx="166" cy="176" r="6"/><circle cx="198" cy="186" r="5"/><circle cx="144" cy="196" r="5"/>
        <circle cx="180" cy="212" r="6"/><circle cx="214" cy="166" r="4"/><circle cx="156" cy="118" r="4"/>
      </g>
      <path d="M132,162 Q180,146 226,172 Q178,196 136,214" fill="none" stroke="#E63946" stroke-width="7" stroke-linecap="round"/>
      <!-- Juicy Lime Wedge floating beside it -->
      <path d="M248,378 A48,48 0 0,0 332,344 Z" fill="#2D6A4F" stroke="{INK}" stroke-width="5"/>
      <path d="M258,372 A38,38 0 0,0 322,346 Z" fill="#9EF01A" stroke="{INK}" stroke-width="3"/>
      {_sparkles([(56,104,18,"#FFE66D"),(308,118,18,"#FFF4DC"),(66,386,15,"#FFE66D")])}
    ''', "33")

    # 34_torta: Epic towering Mexican Torta on crusty toasted bolillo overflowing with avocado, jalapeño, tomato & queso!
    cards["34_torta"] = _wrap("#D62828", "#F77F00", "#FFE66D", f'''
      <!-- Decorative Plate -->
      <ellipse cx="180" cy="364" rx="152" ry="68" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="364" rx="126" ry="48" fill="#00B4D8" opacity="0.28"/>
      <!-- Bottom Toasted Bolillo Bun -->
      <path d="M52,312 L308,312 C300,368 256,386 180,386 C104,386 60,368 52,312 Z" fill="#DDA15E" stroke="{INK}" stroke-width="7"/>
      <!-- Juicy Layers: Carnitas/Milanesa + Melted Queso + Tomato + Avocado + Jalapeño! -->
      <rect x="48" y="274" width="264" height="44" rx="18" fill="#8D5524" stroke="{INK}" stroke-width="6"/>
      <path d="M48,274 L312,274 L296,304 L256,282 L214,312 L172,282 L128,310 L86,282 Z" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="122" cy="256" rx="58" ry="20" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="238" cy="256" rx="58" ry="20" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <!-- Lush Avocado Slices -->
      <ellipse cx="104" cy="232" rx="46" ry="18" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="180" cy="226" rx="52" ry="20" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="256" cy="232" rx="46" ry="18" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      <!-- Crusty Domed Golden Top Bolillo Bun with classic center split -->
      <path d="M46,220 C56,118 304,118 314,220 Z" fill="#F4A261" stroke="{INK}" stroke-width="7"/>
      <path d="M110,162 Q180,144 250,162" fill="none" stroke="#B5651D" stroke-width="9" stroke-linecap="round"/>
      <!-- Pickled Jalapeño + Toothpick crowning the top -->
      <line x1="180" y1="68" x2="180" y2="142" stroke="#DDA15E" stroke-width="7" stroke-linecap="round"/>
      <circle cx="180" cy="96" r="22" fill="#2D6A4F" stroke="{INK}" stroke-width="5"/>
      <circle cx="180" cy="96" r="10" fill="#9EF01A" stroke="{INK}" stroke-width="3"/>
      {_sparkles([(56,96,18,"#FFE66D"),(308,104,18,"#FFF4DC"),(56,424,14,"#FFE66D"),(308,424,15,"#FFE66D")])}
    ''', "34")

    # 35_iced_coffee: Iconic tall iced coffee cup with oat-milk marbling, ice cubes & green straw
    cards["35_iced_coffee"] = _wrap("#FF758F", "#FF8FA3", "#90E0EF", f'''
      <line x1="196" y1="36" x2="174" y2="210" stroke="#2EC4B6" stroke-width="20" stroke-linecap="round"/>
      <line x1="196" y1="36" x2="174" y2="210" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M96,158 C104,96 256,96 264,158 Z" fill="#E0FBFC" opacity="0.88" stroke="{INK}" stroke-width="6"/>
      <polygon points="94,160 266,160 238,432 122,432" fill="#6F4E37" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
      <path d="M104,230 C148,198 208,268 256,222 L248,308 C200,342 152,286 112,324 Z" fill="#FFF4DC" opacity="0.9"/>
      <path d="M116,356 C164,330 202,384 242,358 L236,426 L124,426 Z" fill="#C68B59"/>
      <rect x="116" y="176" width="44" height="44" rx="8" fill="#E0FBFC" opacity="0.88" stroke="{INK}" stroke-width="4" transform="rotate(-10 138 198)"/>
      <rect x="174" y="180" width="46" height="44" rx="8" fill="#E0FBFC" opacity="0.88" stroke="{INK}" stroke-width="4" transform="rotate(12 197 202)"/>
      <rect x="148" y="232" width="42" height="42" rx="8" fill="#E0FBFC" opacity="0.82" stroke="{INK}" stroke-width="4" transform="rotate(6 169 253)"/>
      <rect x="86" y="148" width="188" height="22" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <circle cx="80" cy="252" r="9" fill="#90E0EF" stroke="{INK}" stroke-width="3"/>
      <circle cx="282" cy="276" r="10" fill="#90E0EF" stroke="{INK}" stroke-width="3"/>
      {_sparkles([(56,108,16,"#FFE66D"),(308,118,18,"#FFE66D"),(58,386,14,"#FFF4DC"),(302,390,15,"#FFE66D")])}
    ''', "35")

    # 36_pyramid: Majestic stepped Mexican Pyramid (Chichén Itzá / Teotihuacán) glowing under a golden sun!
    cards["36_pyramid"] = _wrap("#24124A", "#9E2A2B", "#FFB703", f'''
      <!-- Radiant Golden Sun Behind Temple -->
      <circle cx="180" cy="146" r="88" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <circle cx="180" cy="146" r="64" fill="#FFE66D"/>
      <!-- Stepped Mesoamerican Pyramid Tiers -->
      <rect x="134" y="128" width="92" height="44" rx="4" fill="#E9C46A" stroke="{INK}" stroke-width="6"/>
      <rect x="162" y="144" width="36" height="28" fill="#1B1624"/>
      <rect x="108" y="172" width="144" height="38" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <rect x="82" y="210" width="196" height="42" fill="#E9C46A" stroke="{INK}" stroke-width="6"/>
      <rect x="56" y="252" width="248" height="46" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <rect x="30" y="298" width="300" height="52" fill="#E9C46A" stroke="{INK}" stroke-width="6"/>
      <rect x="8" y="350" width="344" height="58" fill="#C98A4B" stroke="{INK}" stroke-width="6"/>
      <!-- Iconic Center Grand Staircase -->
      <polygon points="154,172 206,172 238,408 122,408" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <g stroke="{INK}" stroke-width="4">
        <line x1="152" y1="196" x2="208" y2="196"/>
        <line x1="148" y1="222" x2="212" y2="222"/>
        <line x1="144" y1="248" x2="216" y2="248"/>
        <line x1="140" y1="274" x2="220" y2="274"/>
        <line x1="136" y1="300" x2="224" y2="300"/>
        <line x1="132" y1="326" x2="228" y2="326"/>
        <line x1="128" y1="352" x2="232" y2="352"/>
        <line x1="124" y1="378" x2="236" y2="378"/>
      </g>
      <!-- Lush Jungle / Agave Foreground -->
      <rect x="0" y="406" width="360" height="74" fill="#2D6A4F" stroke="{INK}" stroke-width="5"/>
      <polygon points="16,440 46,374 76,440" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      <polygon points="284,440 314,374 344,440" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      {_sparkles([(52,78,16,"#FFE66D"),(308,82,18,"#FFE66D")])}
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
