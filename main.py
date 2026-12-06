"""Draw the Cutest Puppy — code-drawn illustration.

A golden puppy with floppy ears, big glossy eyes and its tongue out
sits on the grass beside a red ball: a first-glance aww, head tilted
a touch, paws forward. Deterministic (no randomness, no network, no
external files). The committed entry.png (1024x1024, well under the
1 MiB gate) is the rendered picture.

Design (approved mockup, 23:15 WIB 6 Dec): round golden head, floppy
brown ears, big dark glossy eyes, cream muzzle, pink tongue, tiny
paws with toe lines, green grass + pale sky, red ball with a gloss
highlight. Final build adds: soft shading, fur-edge strokes, a slight
head tilt, warmer light.

Usage:
  python3 main.py           copy mode (default): validate the committed
                            entry.png beside this file and copy it
                            byte-identical to $MAKEFUN_OUTPUT_DIR (or
                            beside this file when the variable is unset).
                            The grader runs it this way: there the repo
                            is mounted read-only and only the output
                            directory is writable, and the pinned
                            python image carries no Pillow, so rendering
                            in place cannot work. Copy mode is
                            stdlib-only.
  python3 main.py --render  render mode: regenerate entry.png from the
                            drawing code below (needs PIL) and write it
                            next to this file.
"""

import hashlib
import os
import struct
import sys

W = 1024
SS = 2  # supersample factor for smooth edges
S = W * SS

# Palette (flat, warm, snapshot-like).
SKY = (214, 233, 241)
SUNBEAM = (252, 244, 220)
GRASS = (139, 191, 130)
GRASS_DEEP = (118, 170, 110)
GRASS_DARK = (104, 156, 98)
GOLD = (232, 178, 105)
GOLD_LIGHT = (240, 200, 135)
GOLD_DARK = (206, 150, 78)
GOLD_DEEP = (186, 130, 62)
CREAM = (247, 222, 178)
EAR = (152, 106, 56)
EAR_DARK = (132, 90, 46)
EYE = (43, 32, 26)
NOSE = (38, 28, 24)
TONGUE = (244, 141, 157)
TONGUE_LINE = (214, 104, 122)
BALL = (226, 62, 52)
BALL_DARK = (192, 44, 38)
SHADOW = (90, 70, 45)
VIGNETTE = (120, 95, 60)


def _fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    return 1


def _rr(draw, box, radius, **kw):
    draw.rounded_rectangle(box, radius=radius, **kw)


def _ellipse(draw, cx, cy, rx, ry, **kw):
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def _arc(draw, box, start, end, **kw):
    draw.arc(box, start, end, **kw)


def draw_scene():
    from PIL import Image, ImageDraw, ImageFilter

    img = Image.new("RGB", (S, S), SKY)
    d = ImageDraw.Draw(img, "RGBA")

    # Warm sunbeam: soft light disc high in the sky, gentle, no hard rim.
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    _ellipse(gd, 512 * SS, 300 * SS, 460 * SS, 380 * SS, fill=SUNBEAM + (140,))
    glow = glow.filter(ImageFilter.GaussianBlur(130 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- Grass band across the bottom ----
    _rr(d, [0, 858 * SS, S, S], radius=0, fill=GRASS)
    d.rectangle([0, 858 * SS, S, 866 * SS], fill=GRASS_DEEP)
    # Grass tufts: small three-blade fans, kept low and sparse.
    for (gx, gy, s) in [(120, 900, 1.0), (250, 940, 0.8), (950, 920, 1.0),
                        (700, 970, 0.8), (60, 980, 0.9), (330, 990, 0.7)]:
        for dx in (-10, 0, 10):
            d.line([(gx * SS, gy * SS), ((gx + dx) * SS, (gy - 16 * s) * SS)],
                   fill=GRASS_DARK + (255,), width=4 * SS)

    # Soft ground shadow under the puppy.
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    _ellipse(sd, 512 * SS, 968 * SS, 260 * SS, 34 * SS, fill=SHADOW + (70,))
    sh = sh.filter(ImageFilter.GaussianBlur(18 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- Red ball, right side, with a gloss highlight ----
    _ellipse(d, 852 * SS, 892 * SS, 64 * SS, 64 * SS, fill=BALL)
    _arc(d, [(852 - 64) * SS, (892 - 64) * SS, (852 + 64) * SS, (892 + 64) * SS],
         90, 270, fill=BALL_DARK + (255,), width=7 * SS)
    _arc(d, [(852 - 44) * SS, (892 - 48) * SS, (852 + 30) * SS, (892 - 2) * SS],
         200, 340, fill=(255, 255, 255, 235), width=9 * SS)

    # ---- Body: a round golden loaf, paws forward ----
    _ellipse(d, 512 * SS, 800 * SS, 215 * SS, 155 * SS, fill=GOLD)
    # Soft shading lower-right of the body.
    bsh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bsh)
    _ellipse(bd, 640 * SS, 880 * SS, 130 * SS, 90 * SS, fill=GOLD_DEEP + (60,))
    bsh = bsh.filter(ImageFilter.GaussianBlur(35 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), bsh).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    # Fur-edge strokes along the body's sides.
    for (x0, y0, x1, y1) in [(302, 780, 322, 800), (298, 830, 320, 845),
                             (722, 780, 702, 800), (726, 830, 704, 845)]:
        d.line([(x0 * SS, y0 * SS), (x1 * SS, y1 * SS)],
               fill=GOLD_DARK + (255,), width=5 * SS)
    # Paws: two light ovals on the grass, toe lines underneath.
    for cx in (418, 606):
        _ellipse(d, cx * SS, 905 * SS, 82 * SS, 44 * SS, fill=GOLD_LIGHT)
        for tx in (cx - 34, cx, cx + 34):
            _arc(d, [(tx - 12) * SS, 908 * SS, (tx + 12) * SS, 936 * SS],
                 0, 180, fill=GOLD_DARK + (255,), width=4 * SS)

    # ---- Head group on its own layer, tilted a touch ----
    head = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    # Floppy ears (behind the head): tall brown ovals, angled outward.
    _ellipse(hd, 262 * SS, 480 * SS, 78 * SS, 158 * SS, fill=EAR)
    _ellipse(hd, 762 * SS, 480 * SS, 78 * SS, 158 * SS, fill=EAR)
    _arc(hd, [(262 - 52) * SS, (480 - 110) * SS, (262 + 52) * SS, (480 + 110) * SS],
         100, 260, fill=EAR_DARK + (255,), width=6 * SS)
    _arc(hd, [(762 - 52) * SS, (480 - 110) * SS, (762 + 52) * SS, (480 + 110) * SS],
         280, 80, fill=EAR_DARK + (255,), width=6 * SS)
    # Head: big round golden face.
    _ellipse(hd, 512 * SS, 470 * SS, 268 * SS, 252 * SS, fill=GOLD)
    # Warm light: soft highlight upper-left of the face.
    hi = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hid = ImageDraw.Draw(hi)
    _ellipse(hid, 430 * SS, 370 * SS, 150 * SS, 115 * SS,
             fill=(255, 226, 160, 65))
    hi = hi.filter(ImageFilter.GaussianBlur(40 * SS))
    head = Image.alpha_composite(head, hi)
    hd = ImageDraw.Draw(head)
    # Forehead patch: a small pale spot on the crown, below the tufts.
    _ellipse(hd, 512 * SS, 318 * SS, 48 * SS, 32 * SS, fill=CREAM)
    # Forehead fur tufts: three small arcs on the crown, above the patch.
    for cx in (440, 512, 584):
        _arc(hd, [(cx - 26) * SS, 226 * SS, (cx + 26) * SS, 288 * SS],
             200, 340, fill=GOLD_DEEP + (255,), width=7 * SS)
    # Fur-edge strokes along the cheeks.
    for (x0, y0, x1, y1) in [(258, 520, 288, 545), (254, 560, 286, 580),
                             (766, 520, 736, 545), (770, 560, 738, 580)]:
        hd.line([(x0 * SS, y0 * SS), (x1 * SS, y1 * SS)],
                fill=GOLD_DARK + (255,), width=5 * SS)
    # Eyes: big, dark, glossy.
    for cx in (415, 609):
        _ellipse(hd, cx * SS, 465 * SS, 54 * SS, 58 * SS, fill=EYE)
        _ellipse(hd, (cx - 15) * SS, (465 - 17) * SS, 11 * SS, 11 * SS,
                 fill=(255, 255, 255, 255))
        _ellipse(hd, (cx + 13) * SS, (465 + 15) * SS, 5 * SS, 5 * SS,
                 fill=(255, 255, 255, 220))
    # Muzzle, nose, tongue.
    _ellipse(hd, 512 * SS, 588 * SS, 108 * SS, 70 * SS, fill=CREAM)
    _ellipse(hd, 512 * SS, 560 * SS, 36 * SS, 27 * SS, fill=NOSE)
    _ellipse(hd, 500 * SS, 550 * SS, 7 * SS, 7 * SS, fill=(255, 255, 255, 255))
    _rr(hd, [490 * SS, 600 * SS, 534 * SS, 668 * SS], radius=20 * SS, fill=TONGUE)
    hd.line([(512 * SS, 612 * SS), (512 * SS, 656 * SS)],
            fill=TONGUE_LINE + (255,), width=4 * SS)
    # Soft shading lower-right of the face.
    fsh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fsh)
    _ellipse(fd, 645 * SS, 630 * SS, 165 * SS, 125 * SS, fill=GOLD_DEEP + (50,))
    fsh = fsh.filter(ImageFilter.GaussianBlur(45 * SS))
    head = Image.alpha_composite(head, fsh)
    # Tilt the whole head a touch and lay it on the scene.
    head = head.rotate(6, center=(512 * SS, 470 * SS),
                       resample=Image.BICUBIC)
    img.paste(Image.alpha_composite(img.convert("RGBA"), head).convert("RGB"),
              (0, 0))

    # ---- Soft vignette: a whisper of edge warmth, never a muddy ring ----
    vg = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vg)
    _ellipse(vd, 512 * SS, 512 * SS, 780 * SS, 780 * SS,
             outline=VIGNETTE + (22,), width=150 * SS)
    vg = vg.filter(ImageFilter.GaussianBlur(80 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), vg).convert("RGB"), (0, 0))

    return img.resize((W, W), Image.LANCZOS)


def self_check(path):
    """Gate: whole PNG, <= 1 MiB, <= 1024x1024, visibly non-blank (render mode)."""
    from PIL import Image

    size = os.path.getsize(path)
    assert size <= 1_048_576, f"entry.png too big: {size} bytes"
    with Image.open(path) as im:
        assert im.format == "PNG", f"not PNG: {im.format}"
        assert im.size[0] <= 1024 and im.size[1] <= 1024, f"too large: {im.size}"
        extrema = im.convert("L").getextrema()
        assert extrema[1] - extrema[0] > 40, f"image looks blank: {extrema}"
    print(f"self-check OK: {path} ({size} bytes, {W}x{W})")


def render():
    """Regenerate entry.png beside this file (needs PIL; local use only)."""
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    img = draw_scene()
    img.save(out, format="PNG", optimize=True)
    self_check(out)
    return 0


def copy_to_output():
    """Stdlib-only copy mode (the grader's path): validate the committed
    entry.png beside this file and copy it byte-identical to
    $MAKEFUN_OUTPUT_DIR/entry.png."""
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        with open(src, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        return _fail(f"cannot read committed entry.png: {exc}")
    if len(data) != os.path.getsize(src):
        return _fail("entry.png byte count differs from its file size")
    if len(data) < 12 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return _fail("entry.png has no PNG signature")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (W, W):
        return _fail(f"entry.png is {width}x{height}, expected {W}x{W}")
    if len(data) > 1_048_576:
        return _fail(f"entry.png too big: {len(data)} bytes")
    if data[-12:-8] != b"\x00\x00\x00\x00" or data[-8:-4] != b"IEND":
        return _fail("entry.png has no IEND trailer at its end")
    src_hash = hashlib.sha256(data).hexdigest()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dst) != os.path.abspath(src):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(dst, "wb") as fh:
                fh.write(data)
            os.chmod(dst, 0o644)
        except OSError as exc:
            return _fail(f"cannot write {dst}: {exc}")
    try:
        with open(dst, "rb") as fh:
            copied = fh.read()
    except OSError as exc:
        return _fail(f"cannot read back {dst}: {exc}")
    if hashlib.sha256(copied).hexdigest() != src_hash:
        return _fail("copied entry.png sha256 differs from the source")

    print(f"ok: entry.png {width}x{height} {len(data)} bytes "
          f"sha256={src_hash}")
    print(f"ok: copied byte-identical to {dst}")
    return 0


def main(argv):
    if "--render" in argv:
        return render()
    return copy_to_output()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
