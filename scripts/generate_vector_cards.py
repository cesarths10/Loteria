"""Generate crisp, immediately intuitive retro-screenprint SVG Lotería illustrations.

Every SVG uses bold black ink outlines, warm vintage Lotería sunbursts,
halftone textures, rich shading highlights, and marigold/turquoise/terracotta/
crimson/emerald colors so every card is recognizable in under half a second.
Whenever a .webp is added for any slug, cards.py automatically prefers .webp.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Dict

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "cards"
INK = "#1B1624"
CREAM = "#FFF4DC"


def _sunburst(cx: float, cy: float, r: float, color: str, rays: int = 18) -> str:
    parts = []
    step = 360.0 / rays
    for i in range(rays):
        a1 = math.radians(i * step)
        a2 = math.radians(i * step + step * 0.48)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        parts.append(
            f'<polygon points="{cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" '
            f'fill="{color}" opacity="0.28"/>'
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

    # 03_botzy: Adorable cheeky friendly automation mascot bot flying with cape & lightning bolt
    cards["03_botzy"] = _wrap("#0077B6", "#00B4D8", "#FFE66D", f'''
      <path d="M126,238 C52,256 34,334 54,394 C110,368 156,374 180,352 C204,374 250,368 306,394 C326,334 308,256 234,238 Z" fill="#E63946" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <line x1="180" y1="76" x2="180" y2="118" stroke="{INK}" stroke-width="7"/>
      <circle cx="180" cy="64" r="16" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="96" y="114" width="168" height="118" rx="42" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="74" y="152" width="22" height="44" rx="10" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="264" y="152" width="22" height="44" rx="10" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="114" y="136" width="132" height="72" rx="24" fill="#14213D" stroke="{INK}" stroke-width="5"/>
      <circle cx="152" cy="166" r="14" fill="#00F5D4"/>
      <circle cx="156" cy="162" r="5" fill="#FFF"/>
      <path d="M194,168 Q208,150 222,168" fill="none" stroke="#00F5D4" stroke-width="8" stroke-linecap="round"/>
      <path d="M164,192 Q180,204 196,192" fill="none" stroke="#FFE66D" stroke-width="5" stroke-linecap="round"/>
      <rect x="118" y="242" width="124" height="116" rx="34" fill="#90E0EF" stroke="{INK}" stroke-width="6"/>
      <circle cx="180" cy="298" r="32" fill="#14213D" stroke="{INK}" stroke-width="5"/>
      <polygon points="184,274 166,302 180,302 174,324 196,294 182,294" fill="#FFB703" stroke="{INK}" stroke-width="3"/>
      <path d="M116,274 C76,262 66,226 84,210" fill="none" stroke="{CREAM}" stroke-width="20" stroke-linecap="round"/>
      <path d="M116,274 C76,262 66,226 84,210" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M244,274 C284,262 294,226 276,210" fill="none" stroke="{CREAM}" stroke-width="20" stroke-linecap="round"/>
      <path d="M244,274 C284,262 294,226 276,210" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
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

    # 05_hacker: Unmistakable hooded cyber-hacker over glowing green terminal monitor + cracked padlock + matrix rain!
    cards["05_hacker"] = _wrap("#071019", "#0D2818", "#38B000", f'''
      <!-- Floating Matrix Code Lines (pure graphic glyphs) -->
      <g stroke="#38B000" stroke-width="4" stroke-linecap="round" opacity="0.65">
        <line x1="36" y1="30" x2="36" y2="112" stroke-dasharray="10 10"/>
        <line x1="68" y1="48" x2="68" y2="146" stroke-dasharray="6 12"/>
        <line x1="292" y1="28" x2="292" y2="122" stroke-dasharray="10 10"/>
        <line x1="324" y1="54" x2="324" y2="152" stroke-dasharray="6 12"/>
      </g>
      <!-- Cracked / Unlocked Glowing Security Padlock Floating Top-Right -->
      <g transform="translate(262,56) rotate(12)">
        <path d="M10,24 L10,12 A16,16 0 0,1 42,10 L42,16" fill="none" stroke="#9EF01A" stroke-width="7" stroke-linecap="round"/>
        <rect x="4" y="24" width="44" height="36" rx="8" fill="#38B000" stroke="{INK}" stroke-width="5"/>
        <circle cx="26" cy="40" r="6" fill="{INK}"/>
        <rect x="23" y="42" width="6" height="10" fill="{INK}"/>
      </g>
      <!-- Iconic Hooded Person Shoulders & Deep Pointed Hoodie -->
      <path d="M52,332 C56,238 104,218 180,218 C256,218 304,238 308,332 Z" fill="#1F2436" stroke="{INK}" stroke-width="7"/>
      <!-- Hoodie Hood Contour -->
      <path d="M106,232 C98,134 128,74 180,70 C232,74 262,134 254,232 C228,256 132,256 106,232 Z" fill="#2B3048" stroke="{INK}" stroke-width="7"/>
      <!-- Shadowed Face Opening Inside Hood -->
      <ellipse cx="180" cy="166" rx="54" ry="62" fill="#090D16" stroke="{INK}" stroke-width="5"/>
      <!-- Hoodie Drawstrings -->
      <line x1="154" y1="242" x2="148" y2="294" stroke="#9EF01A" stroke-width="5" stroke-linecap="round"/>
      <line x1="206" y1="242" x2="212" y2="294" stroke="#9EF01A" stroke-width="5" stroke-linecap="round"/>
      <!-- Glowing Cyber Matrix Glasses Reflecting Code -->
      <rect x="130" y="146" width="44" height="26" rx="6" fill="#0B2E13" stroke="#9EF01A" stroke-width="4"/>
      <rect x="186" y="146" width="44" height="26" rx="6" fill="#0B2E13" stroke="#9EF01A" stroke-width="4"/>
      <line x1="174" y1="158" x2="186" y2="158" stroke="#9EF01A" stroke-width="4"/>
      <line x1="138" y1="156" x2="164" y2="156" stroke="#9EF01A" stroke-width="4"/>
      <line x1="142" y1="164" x2="160" y2="164" stroke="#38B000" stroke-width="3"/>
      <line x1="194" y1="156" x2="220" y2="156" stroke="#9EF01A" stroke-width="4"/>
      <line x1="198" y1="164" x2="216" y2="164" stroke="#38B000" stroke-width="3"/>
      <!-- Mischievous Neon Grin -->
      <path d="M162,196 Q180,208 198,194" fill="none" stroke="#9EF01A" stroke-width="4" stroke-linecap="round"/>
      <!-- Front Glowing Green Hacker Laptop with >_ Terminal Symbol -->
      <rect x="52" y="286" width="256" height="148" rx="14" fill="#141B29" stroke="{INK}" stroke-width="7"/>
      <rect x="68" y="302" width="224" height="116" rx="8" fill="#081C15" stroke="#38B000" stroke-width="4"/>
      <!-- Bold >_ Terminal Prompt Icon (unmistakably Hacker!) -->
      <polyline points="96,334 132,358 96,382" fill="none" stroke="#9EF01A" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="146" y1="382" x2="196" y2="382" stroke="#9EF01A" stroke-width="11" stroke-linecap="round"/>
      <!-- Code bars -->
      <line x1="216" y1="336" x2="268" y2="336" stroke="#38B000" stroke-width="7" stroke-linecap="round"/>
      <line x1="216" y1="358" x2="254" y2="358" stroke="#52B788" stroke-width="7" stroke-linecap="round"/>
      <line x1="216" y1="380" x2="272" y2="380" stroke="#38B000" stroke-width="7" stroke-linecap="round"/>
      <!-- Laptop Base -->
      <rect x="30" y="432" width="300" height="20" rx="8" fill="#495057" stroke="{INK}" stroke-width="6"/>
      {_sparkles([(56,192,15,"#9EF01A"),(314,228,16,"#00F5D4")])}
    ''', "05")

    # 06_prod_fire: Expressive cute golden dog ("This Is Fine") sipping steaming mug in roaring server flames
    cards["06_prod_fire"] = _wrap("#9E2A2B", "#E76F51", "#FFB703", f'''
      <!-- Burning Server Rack Left & Right -->
      <rect x="236" y="46" width="94" height="240" rx="10" fill="#2B2D42" stroke="{INK}" stroke-width="6"/>
      <rect x="250" y="68" width="66" height="18" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <rect x="250" y="98" width="66" height="18" rx="4" fill="#FFB703" stroke="{INK}" stroke-width="3"/>
      <rect x="250" y="128" width="66" height="18" rx="4" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      <circle cx="262" cy="168" r="7" fill="#E63946"/><circle cx="284" cy="168" r="7" fill="#FFB703"/>
      <!-- Tall Stylized Cartoon Flames Behind Everything -->
      <path d="M10,360 Q20,165 68,216 Q88,92 146,178 Q186,62 232,166 Q284,88 310,198 Q348,154 352,360 Z" fill="#D62828" stroke="{INK}" stroke-width="6"/>
      <path d="M36,360 Q62,216 112,256 Q148,144 196,226 Q244,154 282,240 Q318,210 330,360 Z" fill="#F77F00" stroke="{INK}" stroke-width="5"/>
      <path d="M74,360 Q112,262 156,288 Q196,204 242,282 Q278,250 296,360 Z" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      <!-- Calm Golden Dog Torso + Shirt Collar -->
      <path d="M78,372 C84,282 216,282 222,372 Z" fill="#2A9D8F" stroke="{INK}" stroke-width="6"/>
      <!-- Floppy Ears -->
      <ellipse cx="90" cy="238" rx="22" ry="48" transform="rotate(14 90 238)" fill="#C98A32" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="210" cy="238" rx="22" ry="48" transform="rotate(-14 210 238)" fill="#C98A32" stroke="{INK}" stroke-width="6"/>
      <!-- Cute Dog Head -->
      <circle cx="150" cy="212" r="58" fill="#F4C067" stroke="{INK}" stroke-width="6"/>
      <!-- Cute Bowler/Dev Cap on top -->
      <path d="M112,164 C118,132 182,132 188,164 Z" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
      <rect x="98" y="158" width="104" height="14" rx="7" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
      <!-- Clear Wide Calm Eyes (spaced nicely!) -->
      <circle cx="126" cy="202" r="14" fill="#FFF" stroke="{INK}" stroke-width="4"/>
      <circle cx="128" cy="202" r="6" fill="{INK}"/>
      <circle cx="174" cy="202" r="14" fill="#FFF" stroke="{INK}" stroke-width="4"/>
      <circle cx="172" cy="202" r="6" fill="{INK}"/>
      <!-- Snout + Totally Fine Smile -->
      <ellipse cx="150" cy="236" rx="30" ry="22" fill="#FFF0CF" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="150" cy="227" rx="12" ry="8" fill="{INK}"/>
      <path d="M132,244 Q150,256 168,244" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <!-- Wooden Desk + Steaming Coffee Mug Held Prominently -->
      <rect x="20" y="366" width="320" height="92" rx="12" fill="#6D4C3D" stroke="{INK}" stroke-width="6"/>
      <rect x="202" y="294" width="66" height="72" rx="12" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <path d="M268,312 C292,312 292,348 268,348" fill="none" stroke="{INK}" stroke-width="7"/>
      <path d="M222,282 Q216,258 230,248 M246,282 Q254,258 242,244" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>
    ''', "06")

    # 07_bender: Cheeky shiny silver retro bending robot with antenna, squinting visor eyes & cigar
    cards["07_bender"] = _wrap("#2B2D42", "#4A4E69", "#FFB703", f'''
      <g fill="{CREAM}" opacity="0.72" stroke="{INK}" stroke-width="3">
        <circle cx="288" cy="212" r="18"/>
        <circle cx="308" cy="184" r="24"/>
        <circle cx="292" cy="148" r="22"/>
      </g>
      <line x1="180" y1="54" x2="180" y2="112" stroke="{INK}" stroke-width="8"/>
      <circle cx="180" cy="48" r="14" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <path d="M116,154 A64,54 0 0,1 244,154 L244,284 L116,284 Z" fill="#ADB5BD" stroke="{INK}" stroke-width="7"/>
      <rect x="128" y="138" width="22" height="140" fill="#DEE2E6" opacity="0.7"/>
      <rect x="104" y="168" width="152" height="58" rx="28" fill="#1B1624" stroke="{INK}" stroke-width="6"/>
      <circle cx="148" cy="197" r="24" fill="#FFF3B0" stroke="{INK}" stroke-width="4"/>
      <circle cx="212" cy="197" r="24" fill="#FFF3B0" stroke="{INK}" stroke-width="4"/>
      <rect x="122" y="170" width="52" height="18" fill="#ADB5BD" stroke="{INK}" stroke-width="3"/>
      <rect x="186" y="170" width="52" height="18" fill="#ADB5BD" stroke="{INK}" stroke-width="3"/>
      <rect x="142" y="192" width="12" height="12" fill="{INK}"/>
      <rect x="206" y="192" width="12" height="12" fill="{INK}"/>
      <rect x="132" y="236" width="96" height="34" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <g stroke="{INK}" stroke-width="3">
        <line x1="156" y1="236" x2="156" y2="270"/>
        <line x1="180" y1="236" x2="180" y2="270"/>
        <line x1="204" y1="236" x2="204" y2="270"/>
        <line x1="132" y1="253" x2="228" y2="253"/>
      </g>
      <g transform="rotate(-12 246 254)">
        <rect x="214" y="246" width="66" height="16" rx="6" fill="#8D5524" stroke="{INK}" stroke-width="4"/>
        <rect x="272" y="246" width="12" height="16" rx="3" fill="#E63946" stroke="{INK}" stroke-width="3"/>
      </g>
      <path d="M98,284 L262,284 L244,442 L116,442 Z" fill="#8D99AE" stroke="{INK}" stroke-width="7"/>
      <rect x="128" y="308" width="104" height="106" rx="10" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <circle cx="216" cy="362" r="9" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <path d="M104,312 C56,334 56,386 112,402" fill="none" stroke="#ADB5BD" stroke-width="22" stroke-linecap="round"/>
      <path d="M104,312 C56,334 56,386 112,402" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M256,312 C304,334 304,386 248,402" fill="none" stroke="#ADB5BD" stroke-width="22" stroke-linecap="round"/>
      <path d="M256,312 C304,334 304,386 248,402" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      {_sparkles([(58,108,16,"#FFB703"),(62,256,14,"#FFE66D")])}
    ''', "07")

    # 09_the_dashboard: Immediately intuitive modern BI Dashboard widescreen monitor with pie chart, rising bar chart, line graph & KPI cards!
    cards["09_the_dashboard"] = _wrap("#0F2C3F", "#1B4965", "#48CAE4", f'''
      <!-- Monitor Stand & Base -->
      <rect x="156" y="352" width="48" height="62" fill="#ADB5BD" stroke="{INK}" stroke-width="6"/>
      <rect x="96" y="406" width="168" height="26" rx="10" fill="#CED4DA" stroke="{INK}" stroke-width="6"/>
      <!-- Sleek Widescreen BI Monitor -->
      <rect x="24" y="68" width="312" height="292" rx="18" fill="#1D2038" stroke="{INK}" stroke-width="7"/>
      <rect x="38" y="82" width="284" height="264" rx="10" fill="#12182B" stroke="#48CAE4" stroke-width="3"/>
      <!-- Top Window Dots & KPI Tiles Row -->
      <circle cx="56" cy="98" r="5" fill="#E63946"/>
      <circle cx="72" cy="98" r="5" fill="#FFB703"/>
      <circle cx="88" cy="98" r="5" fill="#06D6A0"/>
      <rect x="52" y="114" width="76" height="44" rx="8" fill="#1F2D4A" stroke="#00BBF9" stroke-width="3"/>
      <rect x="64" y="126" width="52" height="10" rx="4" fill="#00F5D4"/>
      <rect x="64" y="142" width="34" height="6" rx="3" fill="#90E0EF"/>
      <rect x="142" y="114" width="76" height="44" rx="8" fill="#1F2D4A" stroke="#FFB703" stroke-width="3"/>
      <rect x="154" y="126" width="52" height="10" rx="4" fill="#FFB703"/>
      <rect x="154" y="142" width="40" height="6" rx="3" fill="#FFE66D"/>
      <rect x="232" y="114" width="76" height="44" rx="8" fill="#1F2D4A" stroke="#FF5D8F" stroke-width="3"/>
      <rect x="244" y="126" width="52" height="10" rx="4" fill="#FF5D8F"/>
      <rect x="244" y="142" width="36" height="6" rx="3" fill="#FFADAD"/>
      <!-- Left Widget: Colorful Donut/Pie Chart -->
      <rect x="52" y="170" width="120" height="162" rx="10" fill="#1B263B" stroke="rgba(255,255,255,0.22)" stroke-width="3"/>
      <circle cx="112" cy="240" r="44" fill="#00BBF9" stroke="{INK}" stroke-width="4"/>
      <path d="M112,240 L112,196 A44,44 0 0,1 154,254 Z" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <path d="M112,240 L154,254 A44,44 0 0,1 86,276 Z" fill="#FF5D8F" stroke="{INK}" stroke-width="4"/>
      <circle cx="112" cy="240" r="18" fill="#1B263B" stroke="{INK}" stroke-width="4"/>
      <!-- Legend dots -->
      <circle cx="72" cy="308" r="5" fill="#FFB703"/><rect x="82" y="305" width="24" height="6" rx="3" fill="{CREAM}"/>
      <circle cx="118" cy="308" r="5" fill="#FF5D8F"/><rect x="128" y="305" width="28" height="6" rx="3" fill="{CREAM}"/>
      <!-- Right Top Widget: Rising Bar Chart -->
      <rect x="184" y="170" width="124" height="84" rx="10" fill="#1B263B" stroke="rgba(255,255,255,0.22)" stroke-width="3"/>
      <rect x="198" y="218" width="16" height="26" rx="3" fill="#00BBF9" stroke="{INK}" stroke-width="2"/>
      <rect x="220" y="204" width="16" height="40" rx="3" fill="#06D6A0" stroke="{INK}" stroke-width="2"/>
      <rect x="242" y="192" width="16" height="52" rx="3" fill="#FFB703" stroke="{INK}" stroke-width="2"/>
      <rect x="264" y="182" width="16" height="62" rx="3" fill="#FF5D8F" stroke="{INK}" stroke-width="2"/>
      <rect x="286" y="198" width="12" height="46" rx="3" fill="#9B5DE5" stroke="{INK}" stroke-width="2"/>
      <!-- Right Bottom Widget: Glowing Upward Trend Line Graph -->
      <rect x="184" y="264" width="124" height="68" rx="10" fill="#1B263B" stroke="rgba(255,255,255,0.22)" stroke-width="3"/>
      <polyline points="196,318 220,302 240,310 268,284 294,276" fill="none" stroke="#06D6A0" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="294" cy="276" r="6" fill="#FFE66D" stroke="{INK}" stroke-width="3"/>
      {_sparkles([(54,42,15,"#FFE66D"),(308,44,16,"#00F5D4")])}
    ''', "09")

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

    # 11_1_on_1: Immediately unmistakable 2-tile MS Teams 1-on-1 video call window + sweating dev vs calm manager!
    cards["11_1_on_1"] = _wrap("#4A1E7A", "#2B2D42", "#FFB703", f'''
      <!-- Calendar Invite Alert Pill Above Window -->
      <rect x="108" y="34" width="144" height="58" rx="14" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <rect x="108" y="34" width="144" height="20" rx="10" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <circle cx="136" cy="34" r="6" fill="{INK}"/>
      <circle cx="224" cy="34" r="6" fill="{INK}"/>
      <!-- Bold graphic "1 : 1" bars -->
      <rect x="148" y="61" width="9" height="23" rx="3" fill="{INK}"/>
      <circle cx="180" cy="67" r="4" fill="#E63946"/>
      <circle cx="180" cy="79" r="4" fill="#E63946"/>
      <rect x="203" y="61" width="9" height="23" rx="3" fill="{INK}"/>
      <!-- Main Teams/Zoom Split-Screen Video Call Window -->
      <rect x="22" y="108" width="316" height="314" rx="20" fill="#14182B" stroke="{INK}" stroke-width="7"/>
      <!-- Left Video Tile: Sweating Nervous Dev -->
      <defs>
        <clipPath id="tile_l_11"><rect x="36" y="124" width="138" height="226" rx="12"/></clipPath>
        <clipPath id="tile_r_11"><rect x="186" y="124" width="138" height="226" rx="12"/></clipPath>
      </defs>
      <rect x="36" y="124" width="138" height="226" rx="12" fill="#2A9D8F"/>
      <g clip-path="url(#tile_l_11)">
        <ellipse cx="105" cy="346" rx="52" ry="52" fill="#E76F51" stroke="{INK}" stroke-width="5"/>
        <circle cx="105" cy="238" r="42" fill="#F4C095" stroke="{INK}" stroke-width="6"/>
        <path d="M64,228 C68,184 142,184 146,228 C126,208 86,208 64,228 Z" fill="#2B2D42" stroke="{INK}" stroke-width="4"/>
        <circle cx="90" cy="234" r="9" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="92" cy="234" r="4" fill="{INK}"/>
        <circle cx="120" cy="234" r="9" fill="#FFF" stroke="{INK}" stroke-width="3"/><circle cx="122" cy="234" r="4" fill="{INK}"/>
        <polyline points="88,260 96,254 105,262 114,254 122,260" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
        <path d="M56,196 Q68,218 56,228 Q44,218 56,196 Z" fill="#90E0EF" stroke="{INK}" stroke-width="4"/>
      </g>
      <rect x="36" y="124" width="138" height="226" rx="12" fill="none" stroke="#48CAE4" stroke-width="4"/>
      <!-- Right Video Tile: Calm Boss with Shades -->
      <rect x="186" y="124" width="138" height="226" rx="12" fill="#3A506B"/>
      <g clip-path="url(#tile_r_11)">
        <ellipse cx="255" cy="346" rx="52" ry="52" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
        <circle cx="255" cy="238" r="42" fill="#E8B088" stroke="{INK}" stroke-width="6"/>
        <path d="M214,224 C218,182 292,182 296,224 Z" fill="#1B1624" stroke="{INK}" stroke-width="4"/>
        <rect x="224" y="224" width="26" height="16" rx="5" fill="#141414" stroke="#FFB703" stroke-width="3"/>
        <rect x="258" y="224" width="26" height="16" rx="5" fill="#141414" stroke="#FFB703" stroke-width="3"/>
        <path d="M242,258 Q255,268 270,256" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      </g>
      <rect x="186" y="124" width="138" height="226" rx="12" fill="none" stroke="#FFB703" stroke-width="4"/>
      <!-- Bottom Video Call Controls Bar (Camera, Mic, Red Hang-Up) -->
      <circle cx="116" cy="386" r="18" fill="#2EC4B6" stroke="{INK}" stroke-width="4"/>
      <rect x="106" y="380" width="14" height="12" rx="2" fill="{CREAM}"/>
      <polygon points="120,386 127,380 127,392" fill="{CREAM}"/>
      <circle cx="180" cy="386" r="18" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <rect x="175" y="376" width="10" height="16" rx="5" fill="{INK}"/>
      <circle cx="244" cy="386" r="18" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <rect x="234" y="382" width="20" height="8" rx="4" fill="{CREAM}"/>
      {_sparkles([(48,66,14,"#FFE66D"),(312,68,15,"#00F5D4")])}
    ''', "11")

    # 12_the_cloud: Unmistakable Cloud Storage & Cloud Computing — giant tech cloud holding glowing server racks, DB cylinders & up/down sync arrows!
    cards["12_the_cloud"] = _wrap("#023E8A", "#0077B6", "#90E0EF", f'''
      <!-- Giant Iconic Glowing Cloud Silhouette -->
      <g fill="{CREAM}" stroke="{INK}" stroke-width="7">
        <circle cx="88" cy="214" r="64"/>
        <circle cx="152" cy="144" r="76"/>
        <circle cx="234" cy="162" r="68"/>
        <circle cx="276" cy="222" r="56"/>
        <rect x="86" y="210" width="192" height="68" stroke="none"/>
      </g>
      <line x1="78" y1="278" x2="286" y2="278" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
      <!-- Stacked Cloud Storage Server Drives INSIDE the Cloud -->
      <rect x="108" y="138" width="144" height="36" rx="10" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
      <circle cx="128" cy="156" r="6" fill="#06D6A0"/><circle cx="148" cy="156" r="6" fill="#00F5D4"/>
      <rect x="172" y="150" width="64" height="12" rx="4" fill="#48CAE4"/>
      <rect x="108" y="182" width="144" height="36" rx="10" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
      <circle cx="128" cy="200" r="6" fill="#FFB703"/><circle cx="148" cy="200" r="6" fill="#06D6A0"/>
      <rect x="172" y="194" width="64" height="12" rx="4" fill="#90E0EF"/>
      <rect x="108" y="226" width="144" height="36" rx="10" fill="#1D3557" stroke="{INK}" stroke-width="5"/>
      <circle cx="128" cy="244" r="6" fill="#06D6A0"/><circle cx="148" cy="244" r="6" fill="#FF5D8F"/>
      <rect x="172" y="238" width="64" height="12" rx="4" fill="#48CAE4"/>
      <!-- Bold Upload (Up) & Download (Down) Cloud Storage Arrows -->
      <polygon points="132,302 98,348 118,348 118,412 146,412 146,348 166,348" fill="#06D6A0" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="228,416 194,370 214,370 214,306 242,306 242,370 262,370" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Floating Cloud Folder & Lock Icons -->
      <rect x="34" y="344" width="54" height="42" rx="8" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <path d="M34,352 L54,352 L60,342 L34,342 Z" fill="#FB8500" stroke="{INK}" stroke-width="4"/>
      <rect x="276" y="344" width="48" height="42" rx="8" fill="#90E0EF" stroke="{INK}" stroke-width="5"/>
      <path d="M286,344 L286,330 A14,14 0 0,1 314,330 L314,344" fill="none" stroke="{CREAM}" stroke-width="6"/>
      {_sparkles([(54,84,16,"#FFE66D"),(310,92,18,"#00F5D4")])}
    ''', "12")

    # 15_digital_diva: Glamorous retro-futuristic ROBOT FASHION MODEL strutting a neon runway under spotlight & ring light!
    cards["15_digital_diva"] = _wrap("#7209B7", "#F72585", "#FFE66D", f'''
      <!-- Runway Spotlight Cone & Neon Floor -->
      <polygon points="180,0 56,434 304,434" fill="#FFF4DC" opacity="0.2"/>
      <polygon points="48,480 106,396 254,396 312,480" fill="#1D2038" stroke="#00F5D4" stroke-width="5"/>
      <!-- Glowing Ring-Light Halo Behind Chrome Head -->
      <circle cx="180" cy="156" r="88" fill="none" stroke="{CREAM}" stroke-width="14" opacity="0.88"/>
      <!-- Sleek Futuristic Couture Cape Flowing Behind Robot Model -->
      <path d="M126,238 L44,412 L144,396 L180,356 L216,396 L316,412 L234,238 Z" fill="#FF006E" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Golden Cyber Crown / Twin Couture Antennae -->
      <polygon points="140,94 152,52 180,80 208,52 220,94" fill="#FFB703" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <circle cx="180" cy="76" r="8" fill="#00F5D4" stroke="{INK}" stroke-width="3"/>
      <!-- Sculpted Chrome Robot Model Head -->
      <ellipse cx="180" cy="152" rx="54" ry="62" fill="#E9ECEF" stroke="{INK}" stroke-width="6"/>
      <path d="M148,108 Q166,114 152,188" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity="0.7"/>
      <!-- Chrome Ear Pods + Gold Hoop Earrings -->
      <rect x="116" y="138" width="14" height="32" rx="6" fill="#00F5D4" stroke="{INK}" stroke-width="4"/>
      <rect x="230" y="138" width="14" height="32" rx="6" fill="#00F5D4" stroke="{INK}" stroke-width="4"/>
      <circle cx="118" cy="186" r="15" fill="none" stroke="#FFB703" stroke-width="6"/>
      <circle cx="242" cy="186" r="15" fill="none" stroke="#FFB703" stroke-width="6"/>
      <!-- Dramatic Neon Cat-Eye Cyber Visor Shades -->
      <polygon points="116,134 176,144 168,172 126,168" fill="#14182B" stroke="#00F5D4" stroke-width="4" stroke-linejoin="round"/>
      <polygon points="244,134 184,144 192,172 234,168" fill="#14182B" stroke="#00F5D4" stroke-width="4" stroke-linejoin="round"/>
      <line x1="132" y1="152" x2="162" y2="154" stroke="#FF5D8F" stroke-width="5" stroke-linecap="round"/>
      <line x1="198" y1="154" x2="228" y2="152" stroke="#FF5D8F" stroke-width="5" stroke-linecap="round"/>
      <!-- Fierce Robotic Couture Lips -->
      <path d="M162,188 Q180,200 198,188 Q180,182 162,188 Z" fill="#FF006E" stroke="{INK}" stroke-width="4"/>
      <!-- Segmented Chrome Neck -->
      <rect x="166" y="212" width="28" height="24" rx="6" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <!-- High-Fashion Metallic Gold & Chrome Bodice + Runway Waist -->
      <polygon points="122,238 238,238 208,332 152,332" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="152,332 208,332 246,422 114,422" fill="#00B4D8" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Glowing Holographic Core Gem on Chest -->
      <polygon points="180,256 200,282 180,308 160,282" fill="#00F5D4" stroke="{INK}" stroke-width="4"/>
      <!-- Articulated Chrome Robot Arms Striking Hand-on-Hip Runway Pose! -->
      <polyline points="126,252 80,298 148,332" fill="none" stroke="#DEE2E6" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="126,252 80,298 148,332" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="80" cy="298" r="11" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <polyline points="234,252 280,298 212,332" fill="none" stroke="#DEE2E6" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
      <polyline points="234,252 280,298 212,332" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="280" cy="298" r="11" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(50,86,20,"#FFE66D"),(312,92,22,"#00F5D4"),(58,364,16,"#FFF4DC"),(304,368,18,"#FFE66D")])}
    ''', "15")

    # 16_pinata: Iconic traditional Mexican 7-point star Piñata with vibrant scalloped tissue fringe & bursting candy!
    cards["16_pinata"] = _wrap("#4A1E7A", "#7209B7", "#FFB703", f'''
      <!-- Hanging Rope & Knot -->
      <line x1="180" y1="0" x2="180" y2="86" stroke="#DDA15E" stroke-width="9"/>
      <circle cx="180" cy="84" r="9" fill="#DDA15E" stroke="{INK}" stroke-width="4"/>
      <!-- Flowing Crepe Paper Tassels off every cone tip -->
      <g stroke-width="7" stroke-linecap="round" fill="none">
        <path d="M52,144 Q24,186 38,224" stroke="#00F5D4"/>
        <path d="M308,144 Q336,186 322,224" stroke="#FF006E"/>
        <path d="M50,308 Q26,356 44,398" stroke="#38B000"/>
        <path d="M310,308 Q334,356 316,398" stroke="#00BBF9"/>
        <path d="M180,384 Q162,428 180,466 M180,384 Q202,426 190,462" stroke="#FFE66D"/>
      </g>
      <!-- 6 Classic Striped Star Piñata Cones -->
      <polygon points="180,48 148,154 212,154" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="52,144 150,164 128,222" fill="#00F5D4" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="308,144 210,164 232,222" fill="#FF006E" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="50,308 132,238 158,292" fill="#38B000" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="310,308 228,238 202,292" fill="#00BBF9" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="180,384 148,278 212,278" fill="#E63946" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <!-- Center Spherical Piñata with Ruffled Tissue-Paper Zigzag Stripes -->
      <circle cx="180" cy="224" r="82" fill="#FF5D8F" stroke="{INK}" stroke-width="7"/>
      <polyline points="104,194 120,204 136,194 152,204 168,194 184,204 200,194 216,204 232,194 254,202" fill="none" stroke="#FFB703" stroke-width="14" stroke-linejoin="round"/>
      <polyline points="100,224 118,234 136,224 154,234 172,224 190,234 208,224 226,234 244,224 260,232" fill="none" stroke="#00F5D4" stroke-width="14" stroke-linejoin="round"/>
      <polyline points="108,256 126,266 144,256 162,266 180,256 198,266 216,256 234,266 250,256" fill="none" stroke="#FFE66D" stroke-width="14" stroke-linejoin="round"/>
      <circle cx="180" cy="224" r="82" fill="none" stroke="{INK}" stroke-width="7"/>
      <!-- Wrapped Candies Bursting Below -->
      <g stroke="{INK}" stroke-width="4">
        <polygon points="74,400 88,412 74,424" fill="#00F5D4"/>
        <polygon points="126,400 112,412 126,424" fill="#00F5D4"/>
        <ellipse cx="100" cy="412" rx="18" ry="12" fill="#00F5D4"/>
        <polygon points="234,404 248,416 234,428" fill="#FFB703"/>
        <polygon points="286,404 272,416 286,428" fill="#FFB703"/>
        <ellipse cx="260" cy="416" rx="18" ry="12" fill="#FFB703"/>
        <circle cx="136" cy="446" r="10" fill="#FF006E"/>
        <circle cx="228" cy="446" r="10" fill="#38B000"/>
      </g>
      {_sparkles([(56,74,18,"#FFE66D"),(308,82,18,"#00F5D4")])}
    ''', "16")

    # 17_el_chisme: Two expressive mischievous raccoons whispering dramatically over laptops & steaming teacups!
    cards["17_el_chisme"] = _wrap("#C9184A", "#FF5D8F", "#FFE66D", f'''
      <!-- Dramatic Gossip Bubble Above -->
      <path d="M126,56 L234,56 Q256,56 256,80 L256,116 Q256,138 234,138 L194,138 L180,158 L166,138 L126,138 Q104,138 104,116 L104,80 Q104,56 126,56 Z" fill="#FFE66D" stroke="{INK}" stroke-width="6"/>
      <circle cx="152" cy="97" r="9" fill="#E63946"/>
      <circle cx="180" cy="97" r="9" fill="#E63946"/>
      <circle cx="208" cy="97" r="9" fill="#E63946"/>
      <!-- Left Raccoon Leaning In -->
      <g transform="rotate(8 106 230)">
        <polygon points="62,188 52,148 94,170" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
        <polygon points="146,188 156,148 114,170" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="104" cy="222" rx="58" ry="48" fill="#CED4DA" stroke="{INK}" stroke-width="6"/>
        <ellipse cx="84" cy="218" rx="22" ry="15" fill="#2B2D42"/>
        <ellipse cx="126" cy="218" rx="22" ry="15" fill="#2B2D42"/>
        <circle cx="92" cy="216" r="8" fill="#FFF"/><circle cx="96" cy="216" r="4" fill="{INK}"/>
        <circle cx="132" cy="216" r="8" fill="#FFF"/><circle cx="136" cy="216" r="4" fill="{INK}"/>
        <ellipse cx="110" cy="242" rx="16" ry="10" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>
        <circle cx="114" cy="238" r="6" fill="{INK}"/>
      </g>
      <!-- Right Raccoon Leaning In -->
      <g transform="rotate(-8 254 230)">
        <polygon points="214,188 204,148 246,170" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
        <polygon points="298,188 308,148 266,170" fill="#8D99AE" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="256" cy="222" rx="58" ry="48" fill="#CED4DA" stroke="{INK}" stroke-width="6"/>
        <ellipse cx="234" cy="218" rx="22" ry="15" fill="#2B2D42"/>
        <ellipse cx="276" cy="218" rx="22" ry="15" fill="#2B2D42"/>
        <circle cx="228" cy="216" r="8" fill="#FFF"/><circle cx="224" cy="216" r="4" fill="{INK}"/>
        <circle cx="268" cy="216" r="8" fill="#FFF"/><circle cx="264" cy="216" r="4" fill="{INK}"/>
        <ellipse cx="250" cy="242" rx="16" ry="10" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>
        <circle cx="246" cy="238" r="6" fill="{INK}"/>
      </g>
      <!-- Open Glowing Side-Chat Laptops -->
      <polygon points="32,356 52,272 170,272 158,356" fill="#2EC4B6" stroke="{INK}" stroke-width="6"/>
      <polygon points="202,356 190,272 308,272 328,356" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <!-- Steaming Porcelain Teacup ("Spilling the Tea") Center Foreground -->
      <path d="M132,358 L228,358 L212,424 L148,424 Z" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <path d="M222,370 C248,370 248,408 216,408" fill="none" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="428" rx="64" ry="13" fill="#90E0EF" stroke="{INK}" stroke-width="5"/>
      <path d="M168,348 Q160,324 174,312 M192,348 Q200,324 188,310" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>
      {_sparkles([(48,86,15,"#FFE66D"),(312,86,16,"#90E0EF")])}
    ''', "17")

    # 18_side_quest: Detailed RPG hero with sword & glowing golden treasure chest + giant golden ! marker off the boring main road!
    cards["18_side_quest"] = _wrap("#1B4332", "#2D6A4F", "#95D5B2", f'''
      <!-- Wooden Crossroads Signpost -->
      <rect x="76" y="128" width="16" height="196" fill="#8D5524" stroke="{INK}" stroke-width="5"/>
      <polygon points="28,150 96,150 96,184 28,184 12,167" fill="#ADB5BD" stroke="{INK}" stroke-width="5"/>
      <polygon points="82,196 158,196 176,214 158,232 82,232" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <!-- Giant Floating Golden Quest Exclamation Mark -->
      <rect x="242" y="42" width="46" height="120" rx="22" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <circle cx="265" cy="196" r="24" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <!-- Glowing Golden Treasure Chest in Enchanted Forest -->
      <rect x="196" y="294" width="132" height="98" rx="12" fill="#8D5524" stroke="{INK}" stroke-width="6"/>
      <path d="M192,296 C200,248 324,248 332,296 Z" fill="#B5651D" stroke="{INK}" stroke-width="6"/>
      <rect x="196" y="286" width="132" height="24" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <rect x="248" y="286" width="28" height="44" rx="6" fill="#FFE66D" stroke="{INK}" stroke-width="5"/>
      <!-- Radiant Light Beams Bursting Out of Chest -->
      <polygon points="262,276 206,210 318,210" fill="#FFE66D" opacity="0.34"/>
      <!-- Detailed Heroic RPG Adventurer Striding Toward Chest with Sword & Shield -->
      <circle cx="116" cy="276" r="32" fill="#F4C095" stroke="{INK}" stroke-width="6"/>
      <path d="M84,268 C88,228 148,228 152,268 Z" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <rect x="86" y="308" width="60" height="82" rx="16" fill="#00B4D8" stroke="{INK}" stroke-width="6"/>
      <!-- Hero Shield -->
      <path d="M56,316 L104,316 L104,358 C104,382 80,396 80,396 C80,396 56,382 56,358 Z" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <path d="M70,328 L90,328 L90,356 L80,376 L70,356 Z" fill="#E63946"/>
      <!-- Glowing Hero Sword Raised -->
      <line x1="146" y1="336" x2="206" y2="256" stroke="#90E0EF" stroke-width="14" stroke-linecap="round"/>
      <line x1="146" y1="336" x2="206" y2="256" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
      <line x1="138" y1="316" x2="170" y2="342" stroke="#FFB703" stroke-width="10" stroke-linecap="round"/>
      <line x1="102" y1="390" x2="90" y2="446" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
      <line x1="130" y1="390" x2="152" y2="446" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
      {_sparkles([(188,82,16,"#FFE66D"),(318,124,18,"#FFE66D"),(46,90,14,"#95D5B2")])}
    ''', "18")

    # 21_luchador: Iconic hero close-up of a bold embroidered Mexican Lucha Libre Mask filling the card!
    cards["21_luchador"] = _wrap("#9E2A2B", "#E63946", "#FFB703", f'''
      <!-- Dramatic Gold Championship Starburst Halo -->
      <circle cx="180" cy="238" r="158" fill="#FFB703" opacity="0.22"/>
      <!-- Flowing Red & Gold Shoulder Cape Hints at Base -->
      <path d="M36,480 L76,368 L284,368 L324,480 Z" fill="#FFB703" stroke="{INK}" stroke-width="7"/>
      <path d="M84,480 L114,382 L246,382 L276,480 Z" fill="#1D3557" stroke="{INK}" stroke-width="6"/>
      <!-- Iconic Bold Sculpted Mexican Luchador Mask (Full Heroic Close-Up!) -->
      <ellipse cx="180" cy="232" rx="124" ry="158" fill="#00B4D8" stroke="{INK}" stroke-width="8"/>
      <!-- Decorative Vertical Stitching Seam & Gold Center Crest -->
      <line x1="180" y1="76" x2="180" y2="160" stroke="#FFB703" stroke-width="6" stroke-dasharray="10 8"/>
      <!-- Sweeping Gold & Crimson Aztec Eagle Wing Trim Across Brow & Cheeks -->
      <path d="M180,96 L146,162 L78,124 L106,196 L64,234 L126,246 L180,192 L234,246 L296,234 L254,196 L282,124 L214,162 Z" fill="#FFB703" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <polygon points="180,114 162,158 180,176 198,158" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <!-- Bold Crimson Eye Masks + Intense Luchador Eyes -->
      <path d="M78,194 C102,168 148,176 164,206 C144,228 96,226 78,194 Z" fill="#D62828" stroke="#FFF4DC" stroke-width="4"/>
      <path d="M282,194 C258,168 212,176 196,206 C216,228 264,226 282,194 Z" fill="#D62828" stroke="#FFF4DC" stroke-width="4"/>
      <ellipse cx="126" cy="202" rx="22" ry="13" fill="#FFF" stroke="{INK}" stroke-width="4"/>
      <circle cx="128" cy="202" r="7" fill="{INK}"/>
      <ellipse cx="234" cy="202" rx="22" ry="13" fill="#FFF" stroke="{INK}" stroke-width="4"/>
      <circle cx="232" cy="202" r="7" fill="{INK}"/>
      <!-- Nose Bridge Detail -->
      <polygon points="180,214 164,254 196,254" fill="#0096C7" stroke="#FFB703" stroke-width="4"/>
      <!-- Cutout Chin & Mouth Opening with Heroic Confident Grin -->
      <ellipse cx="180" cy="306" rx="58" ry="38" fill="#E8A87C" stroke="#FFB703" stroke-width="7"/>
      <ellipse cx="180" cy="306" rx="58" ry="38" fill="none" stroke="{INK}" stroke-width="4"/>
      <path d="M142,296 Q180,330 218,296 Z" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      <!-- Ear Openings -->
      <ellipse cx="54" cy="236" rx="14" ry="28" fill="#E8A87C" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="306" cy="236" rx="14" ry="28" fill="#E8A87C" stroke="{INK}" stroke-width="5"/>
      {_sparkles([(52,78,18,"#FFE66D"),(308,78,18,"#FFE66D"),(54,398,15,"#FFF4DC"),(306,398,15,"#FFF4DC")])}
    ''', "21")

    # 22_the_wifi: Immediately recognizable giant glitching Wi-Fi signal icon losing bars + red warning alert badge!
    cards["22_the_wifi"] = _wrap("#0B132B", "#1D3557", "#48CAE4", f'''
      <!-- Giant Iconic Wi-Fi Signal Arcs (Top 2 Faded/Broken, Bottom Bar Struggling!) -->
      <path d="M46,184 A186,186 0 0,1 314,184" fill="none" stroke="#457B9D" stroke-width="26" stroke-linecap="round" stroke-dasharray="32 22" opacity="0.45"/>
      <path d="M84,236 A132,132 0 0,1 276,236" fill="none" stroke="#48CAE4" stroke-width="26" stroke-linecap="round" stroke-dasharray="28 18" opacity="0.65"/>
      <path d="M126,288 A76,76 0 0,1 234,288" fill="none" stroke="#00F5D4" stroke-width="26" stroke-linecap="round"/>
      <!-- Glowing Single Dot (1 Bar Remaining!) -->
      <circle cx="180" cy="346" r="28" fill="#FFB703" stroke="{INK}" stroke-width="7"/>
      <circle cx="180" cy="346" r="12" fill="#FFF4DC"/>
      <!-- Giant Red Warning Exclamation Badge ("No Internet!") -->
      <circle cx="272" cy="142" r="52" fill="#E63946" stroke="{CREAM}" stroke-width="7"/>
      <circle cx="272" cy="142" r="52" fill="none" stroke="{INK}" stroke-width="4"/>
      <rect x="264" y="108" width="16" height="40" rx="7" fill="{CREAM}"/>
      <circle cx="272" cy="166" r="9" fill="{CREAM}"/>
      <!-- Spinning Buffering Wheel Below -->
      <circle cx="180" cy="422" r="26" fill="none" stroke="#90E0EF" stroke-width="8" stroke-dasharray="48 24" stroke-linecap="round"/>
      {_sparkles([(56,92,16,"#FFE66D"),(64,344,15,"#00F5D4"),(302,340,16,"#FFB703")])}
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

    # 24_the_burnout: Unmistakable striped melting wax candle burning wildly at BOTH ends + blinking 1% red battery!
    cards["24_the_burnout"] = _wrap("#24124A", "#6A040F", "#FFB703", f'''
      <!-- Blinking 1% Low Battery Icon Top -->
      <rect x="112" y="42" width="124" height="58" rx="12" fill="#14182B" stroke="{CREAM}" stroke-width="6"/>
      <rect x="236" y="58" width="14" height="26" rx="4" fill="{CREAM}"/>
      <rect x="124" y="54" width="22" height="34" rx="4" fill="#E63946"/>
      <!-- Glowing Aura Behind Both Flames -->
      <circle cx="64" cy="274" r="56" fill="#FFB703" opacity="0.28"/>
      <circle cx="296" cy="274" r="56" fill="#FFB703" opacity="0.28"/>
      <!-- Horizontal Striped Melting Wax Candle Burning at BOTH Ends -->
      <g transform="rotate(-14 180 272)">
        <!-- Left Blazing Flame -->
        <path d="M84,272 C56,232 14,254 16,272 C14,290 56,312 84,272 Z" fill="#E63946" stroke="{INK}" stroke-width="6"/>
        <path d="M78,272 C62,250 38,260 38,272 C38,284 62,294 78,272 Z" fill="#FFE66D"/>
        <!-- Right Blazing Flame -->
        <path d="M276,272 C304,232 346,254 344,272 C346,290 304,312 276,272 Z" fill="#E63946" stroke="{INK}" stroke-width="6"/>
        <path d="M282,272 C298,250 322,260 322,272 C322,284 298,294 282,272 Z" fill="#FFE66D"/>
        <!-- Black Wicks -->
        <line x1="78" y1="272" x2="98" y2="272" stroke="{INK}" stroke-width="7"/>
        <line x1="262" y1="272" x2="282" y2="272" stroke="{INK}" stroke-width="7"/>
        <!-- Wax Candle Cylinder with Red Stripes & Melting Wax Drips -->
        <rect x="96" y="242" width="168" height="60" rx="16" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
        <line x1="128" y1="244" x2="112" y2="300" stroke="#FF5D8F" stroke-width="10"/>
        <line x1="168" y1="244" x2="152" y2="300" stroke="#FF5D8F" stroke-width="10"/>
        <line x1="208" y1="244" x2="192" y2="300" stroke="#FF5D8F" stroke-width="10"/>
        <line x1="248" y1="244" x2="232" y2="300" stroke="#FF5D8F" stroke-width="10"/>
        <rect x="96" y="242" width="168" height="60" rx="16" fill="none" stroke="{INK}" stroke-width="6"/>
        <!-- Dripping Wax Teardrops -->
        <path d="M114,302 Q122,348 136,302" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
        <path d="M222,302 Q232,354 246,302" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      </g>
      <!-- Wax Puddles on Wooden Desk -->
      <rect x="24" y="388" width="312" height="64" rx="12" fill="#6D4C3D" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="122" cy="390" rx="34" ry="10" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="242" cy="390" rx="38" ry="10" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(54,148,16,"#FFB703"),(308,148,16,"#FF5D8F")])}
    ''', "24")

    # 27_axolotl: Adorable smiling pink Mexican Axolotl with fluffy coral gills floating in turquoise Xochimilco waters
    cards["27_axolotl"] = _wrap("#0077B6", "#00B4D8", "#90E0EF", f'''
      <path d="M24,480 Q46,380 86,348 M336,480 Q314,380 274,348" fill="none" stroke="#2EC4B6" stroke-width="18" stroke-linecap="round"/>
      <circle cx="72" cy="112" r="14" fill="#CAF0F8" opacity="0.65" stroke="{INK}" stroke-width="3"/>
      <circle cx="294" cy="96" r="18" fill="#CAF0F8" opacity="0.65" stroke="{INK}" stroke-width="3"/>
      <circle cx="272" cy="144" r="10" fill="#CAF0F8" opacity="0.65" stroke="{INK}" stroke-width="3"/>
      <path d="M180,356 C248,376 286,426 244,448 C196,466 138,426 146,368 Z" fill="#FF8FA3" stroke="{INK}" stroke-width="6"/>
      <g fill="#FF4D6D" stroke="{INK}" stroke-width="5">
        <ellipse cx="78" cy="164" rx="44" ry="18" transform="rotate(24 78 164)"/>
        <ellipse cx="64" cy="204" rx="46" ry="18" transform="rotate(4 64 204)"/>
        <ellipse cx="78" cy="244" rx="42" ry="17" transform="rotate(-20 78 244)"/>
        <ellipse cx="282" cy="164" rx="44" ry="18" transform="rotate(-24 282 164)"/>
        <ellipse cx="296" cy="204" rx="46" ry="18" transform="rotate(-4 296 204)"/>
        <ellipse cx="282" cy="244" rx="42" ry="17" transform="rotate(20 282 244)"/>
      </g>
      <ellipse cx="180" cy="336" rx="64" ry="72" fill="#FFB3C6" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="116" cy="326" rx="22" ry="14" transform="rotate(-24 116 326)" fill="#FFB3C6" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="244" cy="326" rx="22" ry="14" transform="rotate(24 244 326)" fill="#FFB3C6" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="180" cy="212" rx="86" ry="74" fill="#FFC2D1" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="122" cy="228" rx="16" ry="10" fill="#FF758F" opacity="0.65"/>
      <ellipse cx="238" cy="228" rx="16" ry="10" fill="#FF758F" opacity="0.65"/>
      <circle cx="144" cy="202" r="15" fill="{INK}"/>
      <circle cx="139" cy="197" r="5" fill="#FFF"/>
      <circle cx="216" cy="202" r="15" fill="{INK}"/>
      <circle cx="211" cy="197" r="5" fill="#FFF"/>
      <path d="M148,236 Q180,260 212,236" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
      <path d="M156,140 Q180,104 204,140 Z" fill="#FFE66D" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(56,312,16,"#FFE66D"),(306,318,16,"#FFE66D"),(180,78,18,"#FFF4DC")])}
    ''', "27")

    # 28_the_empanada: Crispy golden crescent Colombian empanada with authentic braided crimped edge, ají cup & lime!
    cards["28_the_empanada"] = _wrap("#9E2A2B", "#E63946", "#FFB703", f'''
      <!-- Painted Ceramic Plate -->
      <ellipse cx="180" cy="316" rx="152" ry="88" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="316" rx="126" ry="66" fill="#90E0EF" stroke="#0077B6" stroke-width="5" stroke-dasharray="10 8"/>
      <!-- Steaming Golden Crescent Empanada (tilted tastily!) -->
      <g transform="rotate(-8 180 232)">
        <path d="M44,254 C54,116 306,116 316,254 C264,306 96,306 44,254 Z" fill="#E07A00" stroke="{INK}" stroke-width="7"/>
        <path d="M62,240 C74,138 286,138 298,240 C248,282 112,282 62,240 Z" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
        <!-- Crispy Fried Corn Blister Highlights -->
        <ellipse cx="136" cy="186" rx="22" ry="11" fill="#FFE66D" opacity="0.65"/>
        <ellipse cx="222" cy="204" rx="18" ry="9" fill="#FFE66D" opacity="0.55"/>
        <!-- Authentic Braided / Crimped Repulgue Scallop Rim -->
        <g fill="#F4A261" stroke="{INK}" stroke-width="4">
          <circle cx="64" cy="252" r="14"/><circle cx="94" cy="272" r="14"/>
          <circle cx="128" cy="284" r="14"/><circle cx="164" cy="290" r="14"/>
          <circle cx="200" cy="290" r="14"/><circle cx="236" cy="284" r="14"/>
          <circle cx="270" cy="272" r="14"/><circle cx="298" cy="252" r="14"/>
        </g>
      </g>
      <!-- Vibrant Green Ají Salsa Bowl -->
      <path d="M58,348 L162,348 L146,416 L74,416 Z" fill="#D62828" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="110" cy="348" rx="52" ry="18" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <circle cx="94" cy="346" r="6" fill="#E63946"/><circle cx="126" cy="350" r="5" fill="#FFE66D"/><circle cx="112" cy="342" r="4" fill="#FFF"/>
      <!-- Juicy Lime Wedge with Segments -->
      <path d="M198,378 A58,58 0 0,0 310,378 Z" fill="#2D6A4F" stroke="{INK}" stroke-width="6"/>
      <path d="M210,378 A46,46 0 0,0 298,378 Z" fill="#9EF01A" stroke="{INK}" stroke-width="4"/>
      <line x1="254" y1="378" x2="254" y2="424" stroke="{CREAM}" stroke-width="3"/>
      <line x1="254" y1="378" x2="224" y2="410" stroke="{CREAM}" stroke-width="3"/>
      <line x1="254" y1="378" x2="284" y2="410" stroke="{CREAM}" stroke-width="3"/>
      {_sparkles([(58,92,18,"#FFE66D"),(304,96,18,"#FFF4DC")])}
    ''', "28")

    # 29_mariachi: Vibrant Mexican Mariachi — embroidered gold/black charro sombrero, golden trumpet & guitar
    cards["29_mariachi"] = _wrap("#9E2A2B", "#D62828", "#FFB703", f'''
      <g fill="#FFE66D" stroke="{INK}" stroke-width="4">
        <circle cx="64" cy="108" r="14"/><rect x="74" y="54" width="8" height="54"/>
        <circle cx="294" cy="104" r="14"/><rect x="304" y="50" width="8" height="54"/>
      </g>
      <ellipse cx="180" cy="176" rx="146" ry="50" fill="#1B1624" stroke="#FFB703" stroke-width="7"/>
      <ellipse cx="180" cy="176" rx="124" ry="36" fill="none" stroke="#FFB703" stroke-width="6" stroke-dasharray="12 10"/>
      <path d="M114,164 C118,86 242,86 246,164 Z" fill="#1B1624" stroke="#FFB703" stroke-width="6"/>
      <path d="M126,154 Q180,170 234,154" fill="none" stroke="#E63946" stroke-width="10"/>
      <g transform="rotate(-26 180 318)">
        <rect x="66" y="308" width="184" height="18" rx="6" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
        <polygon points="244,308 294,274 294,358 244,326" fill="#FFE66D" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
        <rect x="140" y="290" width="10" height="22" fill="#FFF4DC" stroke="{INK}" stroke-width="3"/>
        <rect x="158" y="290" width="10" height="22" fill="#FFF4DC" stroke="{INK}" stroke-width="3"/>
        <rect x="176" y="290" width="10" height="22" fill="#FFF4DC" stroke="{INK}" stroke-width="3"/>
      </g>
      <g transform="rotate(24 180 318)">
        <rect x="168" y="182" width="24" height="126" rx="5" fill="#6D4C3D" stroke="{INK}" stroke-width="5"/>
        <ellipse cx="180" cy="316" rx="52" ry="44" fill="#F4A261" stroke="{INK}" stroke-width="6"/>
        <ellipse cx="180" cy="374" rx="64" ry="52" fill="#E76F51" stroke="{INK}" stroke-width="6"/>
        <circle cx="180" cy="322" r="22" fill="#1B1624" stroke="#FFB703" stroke-width="4"/>
        <rect x="152" y="376" width="56" height="12" rx="4" fill="#1B1624"/>
      </g>
      <polygon points="180,224 146,204 146,244" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <polygon points="180,224 214,204 214,244" fill="#E63946" stroke="{INK}" stroke-width="4"/>
      <circle cx="180" cy="224" r="10" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      {_sparkles([(52,258,15,"#FFE66D"),(310,254,16,"#FFE66D")])}
    ''', "29")

    # 30_bandeja_paisa: Rich detailed overflowing Colombian platter with scored chicharrón, fried egg, avocado w/ pit, red beans, rice, plantain & grilled arepa!
    cards["30_bandeja_paisa"] = _wrap("#E76F51", "#F4A261", "#FFE66D", f'''
      <!-- Grand Oval Ceramic Platter -->
      <ellipse cx="180" cy="252" rx="158" ry="164" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="180" cy="252" rx="136" ry="142" fill="#2A9D8F" stroke="{INK}" stroke-width="5"/>
      <!-- Fluffy White Rice Mound -->
      <ellipse cx="132" cy="176" rx="56" ry="44" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <!-- Clay Cazuela of Red Beans -->
      <circle cx="234" cy="180" r="46" fill="#9E2A2B" stroke="{INK}" stroke-width="5"/>
      <circle cx="234" cy="180" r="36" fill="#6A040F"/>
      <ellipse cx="222" cy="172" rx="8" ry="5" fill="#BC4749"/>
      <ellipse cx="246" cy="186" rx="8" ry="5" fill="#BC4749"/>
      <ellipse cx="228" cy="194" rx="7" ry="4" fill="#BC4749"/>
      <!-- Grilled Golden Arepa -->
      <circle cx="102" cy="284" r="42" fill="#FFB703" stroke="{INK}" stroke-width="5"/>
      <line x1="80" y1="276" x2="124" y2="276" stroke="#B5651D" stroke-width="4" stroke-linecap="round"/>
      <line x1="80" y1="292" x2="124" y2="292" stroke="#B5651D" stroke-width="4" stroke-linecap="round"/>
      <!-- Crispy Scored Chicharrón Strip -->
      <g transform="rotate(-8 198 344)">
        <rect x="122" y="324" width="146" height="40" rx="14" fill="#C87528" stroke="{INK}" stroke-width="5"/>
        <line x1="152" y1="324" x2="152" y2="364" stroke="{INK}" stroke-width="4"/>
        <line x1="184" y1="324" x2="184" y2="364" stroke="{INK}" stroke-width="4"/>
        <line x1="216" y1="324" x2="216" y2="364" stroke="{INK}" stroke-width="4"/>
        <line x1="244" y1="324" x2="244" y2="364" stroke="{INK}" stroke-width="4"/>
      </g>
      <!-- Caramelized Sweet Plantain (Tajada) -->
      <ellipse cx="262" cy="274" rx="24" ry="52" fill="#FB8500" stroke="{INK}" stroke-width="5" transform="rotate(18 262 274)"/>
      <ellipse cx="262" cy="274" rx="12" ry="34" fill="#FFE66D" transform="rotate(18 262 274)"/>
      <!-- Fresh Avocado Half with Brown Pit -->
      <ellipse cx="96" cy="216" rx="28" ry="44" fill="#2D6A4F" stroke="{INK}" stroke-width="5" transform="rotate(-24 96 216)"/>
      <ellipse cx="98" cy="218" rx="20" ry="34" fill="#9EF01A" transform="rotate(-24 98 218)"/>
      <circle cx="102" cy="226" r="11" fill="#6D4C3D" stroke="{INK}" stroke-width="3"/>
      <!-- Heroic Sunny-Side-Up Fried Egg Centerpiece -->
      <path d="M134,242 C132,202 222,198 228,242 C234,278 198,298 166,288 C138,284 132,262 134,242 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <circle cx="182" cy="246" r="24" fill="#FFB703" stroke="{INK}" stroke-width="4"/>
      <circle cx="175" cy="238" r="6" fill="#FFF4DC"/>
      {_sparkles([(48,74,18,"#FFE66D"),(314,82,18,"#FFE66D"),(54,424,15,"#FFF4DC"),(308,420,16,"#90E0EF")])}
    ''', "30")

    # 33_elote: Unmistakable Mexican street Elote on a stick — rich golden corn kernels, zigzag crema drizzle, Tajín chili & lime!
    cards["33_elote"] = _wrap("#0096C7", "#2A9D8F", "#FFE66D", f'''
      <!-- Wooden Elote Stick -->
      <rect x="168" y="346" width="24" height="106" rx="8" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <!-- Peeled Green Husk Leaves -->
      <path d="M148,358 C88,354 64,296 92,256 C112,296 134,322 162,334 Z" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <path d="M212,358 C272,354 296,296 268,256 C248,296 226,322 198,334 Z" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <!-- Plump Golden Roasted Corn Cob -->
      <rect x="114" y="64" width="132" height="290" rx="64" fill="#FFB703" stroke="{INK}" stroke-width="7"/>
      <!-- Distinct Rounded Corn Kernel Rows -->
      <g fill="#F4A261" stroke="#C87528" stroke-width="2.5">
        <rect x="130" y="96" width="24" height="22" rx="8"/><rect x="158" y="92" width="24" height="22" rx="8"/><rect x="186" y="92" width="24" height="22" rx="8"/><rect x="212" y="96" width="20" height="22" rx="8"/>
        <rect x="124" y="124" width="24" height="22" rx="8"/><rect x="154" y="124" width="24" height="22" rx="8"/><rect x="184" y="124" width="24" height="22" rx="8"/><rect x="212" y="124" width="24" height="22" rx="8"/>
        <rect x="124" y="256" width="24" height="22" rx="8"/><rect x="154" y="256" width="24" height="22" rx="8"/><rect x="184" y="256" width="24" height="22" rx="8"/><rect x="212" y="256" width="24" height="22" rx="8"/>
        <rect x="130" y="286" width="24" height="22" rx="8"/><rect x="158" y="286" width="24" height="22" rx="8"/><rect x="186" y="286" width="24" height="22" rx="8"/><rect x="212" y="286" width="20" height="22" rx="8"/>
      </g>
      <!-- Classic Zigzag White Crema & Cotija Ribbon Drizzle (looks super appetizing!) -->
      <path d="M126,154 Q180,140 234,158 Q180,176 126,192 Q180,210 234,226 Q180,242 128,252" fill="none" stroke="{CREAM}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M126,154 Q180,140 234,158 Q180,176 126,192 Q180,210 234,226 Q180,242 128,252" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Spicy Red Tajín Chili & Green Cilantro Sprinkles -->
      <g fill="#D62828">
        <circle cx="148" cy="152" r="4"/><circle cx="182" cy="148" r="5"/><circle cx="212" cy="158" r="4"/>
        <circle cx="164" cy="184" r="5"/><circle cx="198" cy="196" r="4"/><circle cx="144" cy="212" r="5"/>
        <circle cx="184" cy="224" r="5"/><circle cx="216" cy="226" r="4"/><circle cx="158" cy="244" r="4"/>
      </g>
      <g fill="#2D6A4F">
        <circle cx="168" cy="156" r="3.5"/><circle cx="196" cy="176" r="3.5"/><circle cx="172" cy="208" r="3.5"/>
      </g>
      <!-- Juicy Lime Wedge -->
      <path d="M244,382 A52,52 0 0,0 336,346 Z" fill="#2D6A4F" stroke="{INK}" stroke-width="5"/>
      <path d="M254,376 A40,40 0 0,0 324,348 Z" fill="#9EF01A" stroke="{INK}" stroke-width="3"/>
      {_sparkles([(56,104,18,"#FFE66D"),(308,118,18,"#FFF4DC"),(66,386,15,"#FFE66D")])}
    ''', "33")

    # 34_torta: Authentic oblong Mexican crusty Bolillo/Telera Torta stacked with milanesa, avocado fans, pickled jalapeños & Oaxaca cheese!
    cards["34_torta"] = _wrap("#9E2A2B", "#F77F00", "#FFE66D", f'''
      <!-- Decorative Mexican Talavera Plate -->
      <ellipse cx="180" cy="368" rx="156" ry="66" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="180" cy="368" rx="130" ry="46" fill="#00B4D8" opacity="0.25"/>
      <!-- Bottom Oblong Crusty Bolillo/Telera Roll -->
      <path d="M28,314 L332,314 C324,368 274,386 180,386 C86,386 36,368 28,314 Z" fill="#DDA15E" stroke="{INK}" stroke-width="7"/>
      <!-- Refried Bean Layer + Crispy Golden Milanesa / Carnitas -->
      <rect x="34" y="298" width="292" height="20" rx="8" fill="#582F0E" stroke="{INK}" stroke-width="4"/>
      <rect x="28" y="264" width="304" height="38" rx="16" fill="#B5651D" stroke="{INK}" stroke-width="6"/>
      <!-- Melted Stringy White Oaxaca Cheese -->
      <path d="M36,266 L324,266 L306,294 L268,274 L224,302 L180,274 L136,300 L92,274 L56,294 Z" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <!-- Sliced Red Tomato & Fresh Green Avocado Fans -->
      <ellipse cx="106" cy="248" rx="56" ry="16" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="254" cy="248" rx="56" ry="16" fill="#E63946" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="92" cy="226" rx="48" ry="16" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="180" cy="222" rx="56" ry="18" fill="#52B788" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="268" cy="226" rx="48" ry="16" fill="#38B000" stroke="{INK}" stroke-width="5"/>
      <!-- Oblong Tapered Golden Telera/Bolillo Top Bread with Classic Double Telera Ridges! -->
      <path d="M26,214 C46,128 314,128 334,214 Z" fill="#F4A261" stroke="{INK}" stroke-width="7"/>
      <path d="M118,144 C126,174 126,192 114,212" fill="none" stroke="#B5651D" stroke-width="8" stroke-linecap="round"/>
      <path d="M242,144 C234,174 234,192 246,212" fill="none" stroke="#B5651D" stroke-width="8" stroke-linecap="round"/>
      <!-- Whole Pickled Green Jalapeño Perched Beside It -->
      <path d="M148,112 C164,84 218,86 230,114 C210,126 168,126 148,112 Z" fill="#2D6A4F" stroke="{INK}" stroke-width="5"/>
      <path d="M228,110 Q242,96 250,104" fill="none" stroke="#52B788" stroke-width="6" stroke-linecap="round"/>
      {_sparkles([(54,96,18,"#FFE66D"),(308,104,18,"#FFF4DC"),(56,424,14,"#FFE66D"),(308,424,15,"#FFE66D")])}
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

    # 36_pyramid: Majestic stepped Mexican Pyramid (Chichén Itzá / Teotihuacán) glowing under a golden sun
    cards["36_pyramid"] = _wrap("#24124A", "#9E2A2B", "#FFB703", f'''
      <circle cx="180" cy="146" r="88" fill="#FFB703" stroke="{INK}" stroke-width="6"/>
      <circle cx="180" cy="146" r="64" fill="#FFE66D"/>
      <rect x="134" y="128" width="92" height="44" rx="4" fill="#E9C46A" stroke="{INK}" stroke-width="6"/>
      <rect x="162" y="144" width="36" height="28" fill="#1B1624"/>
      <rect x="108" y="172" width="144" height="38" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <rect x="82" y="210" width="196" height="42" fill="#E9C46A" stroke="{INK}" stroke-width="6"/>
      <rect x="56" y="252" width="248" height="46" fill="#DDA15E" stroke="{INK}" stroke-width="6"/>
      <rect x="30" y="298" width="300" height="52" fill="#E9C46A" stroke="{INK}" stroke-width="6"/>
      <rect x="8" y="350" width="344" height="58" fill="#C98A4B" stroke="{INK}" stroke-width="6"/>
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
