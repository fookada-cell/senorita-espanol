"""Animated in-video "Subscribe" pop-up (v3 test, idea from Daily Spanish Talks). No voice needed.
popup(age) returns an RGBA image (or None) for `age` seconds after the pop-up starts; it lasts LEN seconds:
pop in -> red SUBSCRIBE + bell -> "click" at 2.2 s -> grey SUBSCRIBED, bell rings -> fade out."""
import math, os
from PIL import Image, ImageDraw, ImageFont

LEN = 6.0
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Montserrat[wght].ttf")
def _mont(s, w="Bold"):
    f = ImageFont.truetype(_F, s); f.set_variation_by_name(w); return f

def _bell(size, ang, color):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size
    d.pieslice([s * .2, s * .12, s * .8, s * .72], 180, 360, fill=color)          # dome
    d.polygon([(s * .2, s * .42), (s * .8, s * .42), (s * .9, s * .72), (s * .1, s * .72)], fill=color)
    d.rounded_rectangle([s * .06, s * .68, s * .94, s * .78], radius=s * .05, fill=color)
    d.ellipse([s * .4, s * .76, s * .6, s * .92], fill=color)                    # clapper
    d.ellipse([s * .45, s * .04, s * .55, s * .14], fill=color)                  # top knob
    return im.rotate(ang, resample=Image.BICUBIC)

_CACHE = {}
def _button(done):
    if done in _CACHE: return _CACHE[done]
    f = _mont(40, "Bold"); text = "SUBSCRIBED" if done else "SUBSCRIBE"
    tmp = ImageDraw.Draw(Image.new("RGB", (4, 4))); tw = tmp.textlength(text, font=f)
    bw, bh, bell = int(tw + 70), 78, 78
    im = Image.new("RGBA", (bw + 18 + bell + 10, bh + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 4, bw, 4 + bh], radius=12, fill=(90, 90, 90, 240) if done else (204, 0, 0, 245))
    d.text((35, 4 + (bh - 48) // 2), text, font=f, fill=(255, 255, 255))
    d.ellipse([bw + 18, 4, bw + 18 + bell, 4 + bh], fill=(255, 255, 255, 235))
    _CACHE[done] = (im, bw)
    return _CACHE[done]

def popup(age, scale=1.0):
    if age < 0 or age > LEN: return None
    done = age >= 2.2
    btn, bw = _button(done)
    im = btn.copy()
    ang = 18 * math.sin((age - 2.2) * 14) * math.exp(-(age - 2.2) * 1.6) if done else 0
    b = _bell(60, ang, (40, 40, 40, 255))
    im.alpha_composite(b, (bw + 18 + 9, 13))
    # cursor "click" just before 2.2 s
    if 1.5 <= age <= 2.6:
        d = ImageDraw.Draw(im); cx, cy = int(bw * .78), 50
        d.polygon([(cx, cy), (cx, cy + 34), (cx + 9, cy + 25), (cx + 16, cy + 40), (cx + 22, cy + 37), (cx + 15, cy + 22), (cx + 27, cy + 22)],
                  fill=(255, 255, 255), outline=(0, 0, 0))
    s = min(1.0, age / 0.25); s = 0.6 + 0.4 * (1 - (1 - s) ** 3) + (0.06 * math.sin(min(1, age / 0.4) * math.pi))
    a = min(1.0, (LEN - age) / 0.5)
    s *= scale
    if s != 1: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im

def paste(frame, age, x, y):
    """Composite the pop-up onto an RGBA frame with its left-bottom corner anchored at (x, y)."""
    p = popup(age)
    if p is not None: frame.alpha_composite(p, (int(x), int(y - p.height)))
    return frame

def paste_center(frame, age, cx, cy, scale=1.6):
    """Bigger pop-up centred on (cx, cy) (owner's request from EP10 onward)."""
    p = popup(age, scale)
    if p is not None: frame.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    return frame
