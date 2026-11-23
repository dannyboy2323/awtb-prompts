"""Compose the AWTB postcard: comic background + Daniel + Danny selfie layers.

Step 4 of the postcard pipeline (see docs/postcard-pipeline.md). Inputs are the
background scene and two cutouts of the characters; output is the final postcard.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

# Preset layouts: (center_x, bottom_y, height) as fractions of canvas, per character.
@dataclass(frozen=True)
class Placement:
    """Where a cutout goes: horizontal center, bottom edge, and height, all as canvas fractions."""

    cx: float
    bottom: float
    height: float


PRESETS: dict[str, dict[str, Placement]] = {
    "selfie": {
        "daniel": Placement(0.40, 1.05, 0.92),
        "danny": Placement(0.63, 1.05, 0.88),
    },
}


def remove_background(img: Image.Image) -> Image.Image:
    """Return an RGBA cutout using rembg (optional dependency)."""
    try:
        from rembg import remove  # type: ignore
    except ImportError as exc:  # pragma: no cover - exercised only without rembg
        raise SystemExit("rembg not installed: pip install rembg") from exc
    return remove(img.convert("RGBA"))


def trim(img: Image.Image) -> Image.Image:
    """Crop transparent margins so placement is based on the visible subject."""
    img = img.convert("RGBA")
    box = img.getchannel("A").getbbox()
    return img.crop(box) if box else img


def place(canvas: Image.Image, cutout: Image.Image, p: Placement) -> None:
    """Scale ``cutout`` to ``p.height`` of the canvas and paste it in place with alpha."""
    cutout = trim(cutout)
    h = max(1, round(canvas.height * p.height))
    w = max(1, round(cutout.width * h / cutout.height))
    cutout = cutout.resize((w, h), Image.LANCZOS)
    x = round(canvas.width * p.cx - w / 2)
    y = round(canvas.height * p.bottom - h)
    canvas.alpha_composite(cutout, (max(x, 0), max(y, 0))) if x >= 0 and y >= 0 else _paste_clipped(canvas, cutout, x, y)


def _paste_clipped(canvas: Image.Image, cutout: Image.Image, x: int, y: int) -> None:
    """Paste with alpha when the cutout extends past the canvas edge."""
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(cutout, (x, y), cutout)
    canvas.alpha_composite(layer)


def compose(background: Image.Image, daniel: Image.Image, danny: Image.Image, preset: str = "selfie") -> Image.Image:
    """Layer Daniel then Danny over the background using the named preset; returns RGB."""
    layout = PRESETS[preset]
    canvas = background.convert("RGBA")
    place(canvas, daniel, layout["daniel"])
    place(canvas, danny, layout["danny"])
    return canvas.convert("RGB")


def main(argv: list[str] | None = None) -> None:
    """CLI entry point."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--background", required=True)
    ap.add_argument("--daniel", required=True)
    ap.add_argument("--danny", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--preset", default="selfie", choices=sorted(PRESETS))
    ap.add_argument("--remove-bg", action="store_true", help="strip backgrounds from the two character images")
    a = ap.parse_args(argv)
    bg = Image.open(a.background)
    dl, dy = Image.open(a.daniel), Image.open(a.danny)
    if a.remove_bg:
        dl, dy = remove_background(dl), remove_background(dy)
    out = compose(bg, dl, dy, a.preset)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    out.save(a.out, quality=90)


if __name__ == "__main__":
    main()
