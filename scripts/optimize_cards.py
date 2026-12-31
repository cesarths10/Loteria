"""Convert raw card artwork (.jpg/.png) into crisp 360x480 WebP cards for Streamlit Cloud.

Usage:
    .venv\\Scripts\\python.exe scripts/optimize_cards.py [source_dir]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from PIL import Image

TARGET_W, TARGET_H = 360, 480
OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "cards"

# Slight inner trim on generated cards that had a thin paper border
TRIM_SLUGS = {"02_ai_agent", "09_the_dashboard"}


def center_crop_to_aspect(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    w, h = img.size
    target_ratio = target_w / target_h
    cur_ratio = w / h
    if cur_ratio > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        return img.crop((left, 0, left + new_w, h))
    else:
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        return img.crop((0, top, w, top + new_h))


def optimize_directory(src_dir: Path) -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    slug_pattern = re.compile(r"^(\d{2}_[a-z0-9_]+?)(?:_\d{10,})?\.(jpg|jpeg|png|webp)$", re.I)
    count = 0

    for path in sorted(src_dir.iterdir()):
        if not path.is_file():
            continue
        m = slug_pattern.match(path.name)
        if not m:
            continue
        slug = m.group(1).lower()
        with Image.open(path) as im:
            im = im.convert("RGB")
            if slug in TRIM_SLUGS:
                w, h = im.size
                dx, dy = int(w * 0.042), int(h * 0.042)
                im = im.crop((dx, dy, w - dx, h - dy))
            im = center_crop_to_aspect(im, TARGET_W, TARGET_H)
            im = im.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
            out_path = OUT_DIR / f"{slug}.webp"
            im.save(out_path, format="WEBP", quality=82, method=6)
            kb = out_path.stat().st_size / 1024
            print(f"[OK] {slug}.webp ({kb:.1f} KB)")
            count += 1
    return count


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else (
        Path(__file__).resolve().parent.parent / "assets" / "raw_cards"
    )
    if not src.exists():
        print(f"Source directory not found: {src}")
        sys.exit(1)
    n = optimize_directory(src)
    print(f"Optimized {n} cards into {OUT_DIR}")
