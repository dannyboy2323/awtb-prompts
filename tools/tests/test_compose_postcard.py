"""Tests for tools/compose_postcard.py."""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import compose_postcard as cp  # noqa: E402


def _cutout(color, size=(200, 400)):
    """Opaque rectangle with a transparent margin."""
    img = Image.new("RGBA", (size[0] + 40, size[1] + 40), (0, 0, 0, 0))
    img.paste(Image.new("RGBA", size, color), (20, 20))
    return img


def test_trim_removes_transparent_margin():
    assert cp.trim(_cutout((255, 0, 0, 255))).size == (200, 400)


def test_compose_layers_both_characters():
    bg = Image.new("RGB", (1000, 1000), (0, 0, 255))
    out = cp.compose(bg, _cutout((255, 0, 0, 255)), _cutout((0, 255, 0, 255)))
    assert out.size == (1000, 1000)
    assert out.getpixel((400, 700)) == (255, 0, 0)  # Daniel
    assert out.getpixel((630, 700)) == (0, 255, 0)  # Danny on top at his center
    assert out.getpixel((5, 5)) == (0, 0, 255)  # background untouched


def test_cli_writes_file(tmp_path):
    Image.new("RGB", (400, 400), "blue").save(tmp_path / "bg.png")
    _cutout((255, 0, 0, 255)).save(tmp_path / "a.png")
    _cutout((0, 255, 0, 255)).save(tmp_path / "b.png")
    out = tmp_path / "o" / "p.webp"
    cp.main(["--background", str(tmp_path / "bg.png"), "--daniel", str(tmp_path / "a.png"),
             "--danny", str(tmp_path / "b.png"), "--out", str(out)])
    assert out.exists()
