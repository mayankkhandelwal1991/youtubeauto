"""Draws branding/logo.png (800x800), banner.png (2560x1440) and watermark.png (150x150) for every channel.

    .venv/bin/python ALL_Channel/_generator/make_images.py ALL_Channel [slug ...]
"""
import colorsys
import math
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_all  # noqa: E402

BOLD = ['/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
REG = ['/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
MED = ['/usr/share/fonts/truetype/ubuntu/Ubuntu-M.ttf'] + BOLD
SYM = ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']

ICON = {   # glyph, or a name drawn by hand
 'office': '☕', 'cricket': 'cricket', 'movies': 'clapper', 'dance': '♫', 'comedy': '☺', 'cooking': 'pot',
 'finance': '₹', 'health': '♥', 'travel': '✈', 'gaming': 'controller', 'study': '✎', 'english': 'Aa',
 'stories': 'book', 'devotional': 'diya', 'mystery': 'magnifier', 'auto': 'car',
}
ICON_SLUG = {
 'daily-fact-dose': '⚡', 'cosmos-in-a-minute': 'planet', 'tech-made-simple': '⚙', 'ai-tools-explained': '⚛',
 'morning-mindset-daily': '☀', 'history-in-60': 'hourglass', 'little-learners-abc': 'ABC', 'wild-animal-facts': 'paw',
 'mind-facts-daily': '☯', 'riddle-me-quick': '?', 'bachchon-ki-kahaniyan': '★', 'kids-dance-time': '♪',
 'myth-or-fact-daily': '?', 'gk-quiz-daily': '?', 'cricket-quiz-time': '?', 'movie-quiz-night': '?',
 'word-of-the-day': 'Aa', 'maths-tricks-daily': '÷', 'scam-alert-daily': '⚠', 'yoga-daily': '☯',
 'sleep-better-daily': '☾', 'chai-lovers-club': '☕', 'pun-intended-daily': '☺', 'funny-shayari-daily': '✎',
}

_fonts = {}


def font(paths, size):
    key = (tuple(paths), size)
    if key not in _fonts:
        for p in paths:
            if os.path.exists(p):
                _fonts[key] = ImageFont.truetype(p, size)
                break
    return _fonts[key]


def hex_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def shade(c, f):
    """f<1 darker, f>1 lighter (towards white)."""
    if f <= 1:
        return tuple(int(v * f) for v in c)
    return tuple(int(v + (255 - v) * (f - 1)) for v in c)


def for_white_text(c):
    """Darken until white text on it reaches 4.5:1."""
    while (1.05) / (lum(c) + 0.05) < 4.5:
        c = shade(c, 0.92)
    return c


def hue_shift(c, deg):
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in c))
    r, g, b = colorsys.hls_to_rgb((h + deg / 360) % 1, l, s)
    return tuple(int(v * 255) for v in (r, g, b))


def palette(c, idx_in_group):
    hexes = re.findall(r'#[0-9A-Fa-f]{6}', c['colors'])
    base = hex_rgb(hexes[0])
    if c['group'] != 'core':
        base = hue_shift(base, ((idx_in_group % 5) - 2) * 9)   # channels in a group differ slightly
    base = for_white_text(base)
    accent = hex_rgb(hexes[1]) if c['group'] == 'core' and len(hexes) > 1 else shade(hue_shift(base, 35), 1.55)
    if lum(accent) < 0.25:
        accent = shade(accent, 1.6)
    return base, accent


def gradient(w, h, top, bottom, diagonal=True):
    g = Image.new('RGB', (w, h))
    px = g.load()
    for y in range(h):
        for x in range(0, w, 1) if not diagonal else range(w):
            t = (x / w * 0.35 + y / h * 0.65) if diagonal else y / h
            px[x, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return g


def fast_gradient(w, h, a, b):
    small = gradient(64, 36 if w > h else 64, a, b)
    return small.resize((w, h), Image.BICUBIC)


def draw_icon(d, kind, cx, cy, size, fg, bg):
    """Draw icon centred at (cx, cy), roughly size x size, in colour fg on background bg."""
    s = size / 2
    lw = max(4, int(size * 0.07))
    if kind == 'cricket':
        r = s * 0.42
        bx, by = cx + s * 0.38, cy + s * 0.42
        # bat: angled rounded rectangle
        ang = math.radians(-40)
        def rot(px, py):
            return (cx - s * 0.25 + px * math.cos(ang) - py * math.sin(ang), cy - s * 0.05 + px * math.sin(ang) + py * math.cos(ang))
        blade = [rot(-s * 0.18, -s * 0.15), rot(s * 0.18, -s * 0.15), rot(s * 0.18, s * 0.85), rot(-s * 0.18, s * 0.85)]
        handle = [rot(-s * 0.06, -s * 0.85), rot(s * 0.06, -s * 0.85), rot(s * 0.06, -s * 0.15), rot(-s * 0.06, -s * 0.15)]
        d.polygon(blade, fill=fg)
        d.polygon(handle, fill=fg)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=fg)
        d.arc([bx - r * 1.6, by - r * 0.9, bx + r * 0.2, by + r * 0.9], -50, 50, fill=bg, width=max(3, lw // 2))
    elif kind == 'clapper':
        d.rounded_rectangle([cx - s, cy - s * 0.25, cx + s, cy + s * 0.85], radius=s * 0.1, fill=fg)
        top = [(cx - s, cy - s * 0.45), (cx + s * 0.95, cy - s * 0.85), (cx + s, cy - s * 0.6), (cx - s * 0.95, cy - s * 0.2)]
        d.polygon(top, fill=fg)
        for k in range(4):
            x0 = cx - s * 0.7 + k * s * 0.45
            d.line([(x0, cy - s * 0.38 - k * s * 0.09), (x0 + s * 0.2, cy - s * 0.25 - k * s * 0.09)], fill=bg, width=lw)
        d.line([(cx - s, cy - s * 0.25), (cx + s, cy - s * 0.25)], fill=bg, width=max(3, lw // 2))
    elif kind == 'pot':
        d.chord([cx - s * 0.85, cy - s * 0.6, cx + s * 0.85, cy + s * 0.85], 0, 180, fill=fg)
        d.rectangle([cx - s * 0.85, cy - s * 0.05, cx + s * 0.85, cy + s * 0.12], fill=fg)
        d.rounded_rectangle([cx - s, cy - s * 0.2, cx + s, cy - s * 0.02], radius=s * 0.08, fill=fg)
        for k in (-0.4, 0, 0.4):
            x = cx + s * k
            d.arc([x - s * 0.12, cy - s * 0.95, x + s * 0.12, cy - s * 0.6], 90, 270, fill=fg, width=lw)
            d.arc([x - s * 0.12, cy - s * 0.65, x + s * 0.12, cy - s * 0.3], 270, 90, fill=fg, width=lw)
    elif kind == 'controller':
        d.rounded_rectangle([cx - s, cy - s * 0.45, cx + s, cy + s * 0.35], radius=s * 0.4, fill=fg)
        d.ellipse([cx - s, cy - s * 0.2, cx - s * 0.3, cy + s * 0.75], fill=fg)
        d.ellipse([cx + s * 0.3, cy - s * 0.2, cx + s, cy + s * 0.75], fill=fg)
        px, py, a = cx - s * 0.5, cy - s * 0.05, s * 0.22
        d.rectangle([px - a, py - a * 0.3, px + a, py + a * 0.3], fill=bg)
        d.rectangle([px - a * 0.3, py - a, px + a * 0.3, py + a], fill=bg)
        for dx, dy in ((0.45, -0.18), (0.65, 0.02), (0.45, 0.22), (0.25, 0.02)):
            r = s * 0.08
            d.ellipse([cx + s * dx - r, cy + s * dy - r, cx + s * dx + r, cy + s * dy + r], fill=bg)
    elif kind == 'book':
        d.polygon([(cx, cy - s * 0.55), (cx - s, cy - s * 0.75), (cx - s, cy + s * 0.6), (cx, cy + s * 0.8)], fill=fg)
        d.polygon([(cx, cy - s * 0.55), (cx + s, cy - s * 0.75), (cx + s, cy + s * 0.6), (cx, cy + s * 0.8)], fill=fg)
        d.line([(cx, cy - s * 0.5), (cx, cy + s * 0.78)], fill=bg, width=lw)
        for k in range(3):
            y = cy - s * 0.35 + k * s * 0.3
            d.line([(cx - s * 0.8, y - s * 0.08), (cx - s * 0.2, y + s * 0.05)], fill=bg, width=max(2, lw // 2))
            d.line([(cx + s * 0.2, y + s * 0.05), (cx + s * 0.8, y - s * 0.08)], fill=bg, width=max(2, lw // 2))
    elif kind == 'diya':
        d.chord([cx - s, cy - s * 0.3, cx + s, cy + s * 0.8], 0, 180, fill=fg)
        d.polygon([(cx + s * 0.75, cy + s * 0.25), (cx + s * 1.0, cy - s * 0.05), (cx + s * 0.95, cy + s * 0.3)], fill=fg)
        d.ellipse([cx - s * 0.18, cy - s * 0.75, cx + s * 0.18, cy - s * 0.05], fill=fg)
        d.polygon([(cx - s * 0.17, cy - s * 0.45), (cx, cy - s * 1.0), (cx + s * 0.17, cy - s * 0.45)], fill=fg)
    elif kind == 'magnifier':
        r = s * 0.55
        ox, oy = cx - s * 0.2, cy - s * 0.2
        d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=fg, width=int(lw * 1.6))
        d.line([(ox + r * 0.7, oy + r * 0.7), (cx + s * 0.95, cy + s * 0.95)], fill=fg, width=int(lw * 2.4))
    elif kind == 'car':
        d.rounded_rectangle([cx - s, cy - s * 0.1, cx + s, cy + s * 0.45], radius=s * 0.15, fill=fg)
        d.polygon([(cx - s * 0.6, cy - s * 0.1), (cx - s * 0.35, cy - s * 0.55), (cx + s * 0.35, cy - s * 0.55),
                   (cx + s * 0.65, cy - s * 0.1)], fill=fg)
        for k in (-0.55, 0.55):
            r = s * 0.25
            x = cx + s * k
            d.ellipse([x - r, cy + s * 0.45 - r, x + r, cy + s * 0.45 + r], fill=fg, outline=bg, width=lw)
        d.polygon([(cx - s * 0.45, cy - s * 0.15), (cx - s * 0.3, cy - s * 0.45), (cx - s * 0.03, cy - s * 0.45),
                   (cx - s * 0.03, cy - s * 0.15)], fill=bg)
        d.polygon([(cx + s * 0.03, cy - s * 0.15), (cx + s * 0.03, cy - s * 0.45), (cx + s * 0.3, cy - s * 0.45),
                   (cx + s * 0.48, cy - s * 0.15)], fill=bg)
    elif kind == 'hourglass':
        d.rectangle([cx - s * 0.7, cy - s, cx + s * 0.7, cy - s * 0.85], fill=fg)
        d.rectangle([cx - s * 0.7, cy + s * 0.85, cx + s * 0.7, cy + s], fill=fg)
        d.polygon([(cx - s * 0.55, cy - s * 0.85), (cx + s * 0.55, cy - s * 0.85), (cx + s * 0.08, cy), (cx - s * 0.08, cy)], fill=fg)
        d.polygon([(cx - s * 0.08, cy), (cx + s * 0.08, cy), (cx + s * 0.55, cy + s * 0.85), (cx - s * 0.55, cy + s * 0.85)], fill=fg)
        d.polygon([(cx - s * 0.3, cy - s * 0.6), (cx + s * 0.3, cy - s * 0.6), (cx, cy - s * 0.12)], fill=bg)
    elif kind == 'planet':
        r = s * 0.55
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fg)
        d.arc([cx - s, cy - s * 0.3, cx + s, cy + s * 0.3], 160, 380, fill=fg, width=lw)
        d.arc([cx - s * 0.98, cy - s * 0.28, cx + s * 0.98, cy + s * 0.28], 0, 180, fill=bg, width=max(2, lw // 3))
    elif kind == 'paw':
        d.ellipse([cx - s * 0.5, cy - s * 0.05, cx + s * 0.5, cy + s * 0.8], fill=fg)
        for dx, dy in ((-0.75, -0.2), (-0.3, -0.7), (0.3, -0.7), (0.75, -0.2)):
            r = s * 0.22
            d.ellipse([cx + s * dx - r, cy + s * dy - r * 1.2, cx + s * dx + r, cy + s * dy + r * 1.2], fill=fg)
    else:   # text or glyph
        is_word = len(kind) > 1 or kind in '?÷'
        paths = BOLD if is_word else SYM
        target = size * (0.75 if len(kind) > 2 else 1.0)
        f = font(paths, int(target))
        b = d.textbbox((0, 0), kind, font=f)
        scale = min(size / max(1, b[2] - b[0]), size / max(1, b[3] - b[1]))
        f = font(paths, max(10, int(target * min(scale, 1.6))))
        b = d.textbbox((0, 0), kind, font=f)
        d.text((cx - (b[0] + b[2]) / 2, cy - (b[1] + b[3]) / 2), kind, font=f, fill=fg)


def initials(name):
    w = re.findall(r"[A-Za-z0-9']+", name)
    return ''.join(x[0] for x in w).upper()[:3]


def fit(d, text, paths, max_w, start, min_size=20):
    size = start
    while size > min_size:
        f = font(paths, size)
        b = d.textbbox((0, 0), text, font=f)
        if b[2] - b[0] <= max_w:
            return f, b
        size -= 4
    f = font(paths, min_size)
    return f, d.textbbox((0, 0), text, font=f)


def wrap(d, text, paths, size, max_w):
    f = font(paths, size)
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textbbox((0, 0), t, font=f)[2] <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return f, lines


def icon_of(c):
    return ICON_SLUG.get(c['slug']) or ICON.get(c['group'], '★')


def make_logo(c, base, accent, size=800):
    S = size * 2   # draw at 2x, then downscale for smooth edges
    img = fast_gradient(S, S, shade(base, 1.25), shade(base, 0.7))
    d = ImageDraw.Draw(img)
    # soft accent ring inside YouTube's circle crop
    m = S * 0.06
    d.ellipse([m, m, S - m, S - m], outline=accent, width=int(S * 0.018))
    draw_icon(d, icon_of(c), S / 2, S * 0.40, S * 0.32, (255, 255, 255), base)
    ini = initials(c['name'])
    f, b = fit(d, ini, BOLD, S * 0.5, int(S * 0.19))
    d.text((S / 2 - (b[0] + b[2]) / 2, S * 0.70 - (b[1] + b[3]) / 2), ini, font=f, fill=(255, 255, 255))
    return img.resize((size, size), Image.LANCZOS)


def make_banner(c, base, accent, logo):
    W, H = 2560, 1440
    img = fast_gradient(W, H, shade(base, 1.2), shade(base, 0.55))
    # decoration: big faint icon and circles outside the text-safe area (507..2053, 508..931)
    deco = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(deco)
    a = accent + (40,)
    for (x, y, r) in ((260, 250, 420), (2330, 1220, 520), (2380, 180, 160), (180, 1250, 120)):
        dd.ellipse([x - r, y - r, x + r, y + r], outline=a, width=26)
    draw_icon(dd, icon_of(c), 2280, 720, 520, (255, 255, 255, 28), (0, 0, 0, 0))
    img = Image.alpha_composite(img.convert('RGBA'), deco)
    d = ImageDraw.Draw(img)
    # logo disc at left of the safe area
    L = 330
    lg = logo.resize((L, L), Image.LANCZOS)
    mask = Image.new('L', (L * 4, L * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, L * 4 - 1, L * 4 - 1], fill=255)
    mask = mask.resize((L, L), Image.LANCZOS)
    lx, ly = 540, 720 - L // 2
    shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse([lx + 8, ly + 14, lx + L + 8, ly + L + 14], fill=(0, 0, 0, 90))
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(14)))
    img.paste(lg, (lx, ly), mask)
    d = ImageDraw.Draw(img)
    tx = lx + L + 60
    max_w = 2040 - tx
    name = c['name'].upper()
    f, b = fit(d, name, BOLD, max_w, 130, 60)
    name_h = b[3] - b[1]
    tf, tlines = wrap(d, c['tagline'], REG, 50, max_w)
    tlines = tlines[:2]
    pill = ('NEW VIDEOS EVERY WEEK' if c['prod'] == 'film' else 'NEW SHORT DAILY  •  %s IST' % gen_all.time12(c['time']).upper())
    pf = font(MED, 36)
    pb = d.textbbox((0, 0), pill, font=pf)
    hf = font(MED, 40)
    handle = '@' + c['handle']
    hb = d.textbbox((0, 0), handle, font=hf)
    block = name_h + 24 + len(tlines) * 62 + 26 + (pb[3] - pb[1]) + 36 + 22 + (hb[3] - hb[1])
    assert block <= 423, (c['slug'], block)
    y = 720 - block / 2
    d.text((tx - b[0], y - b[1]), name, font=f, fill=(255, 255, 255))
    y += name_h + 24
    for line in tlines:
        lb = d.textbbox((0, 0), line, font=tf)
        d.text((tx - lb[0], y - lb[1]), line, font=tf, fill=shade(accent, 1.25))
        y += 62
    y += 26
    pw, ph = pb[2] - pb[0] + 64, pb[3] - pb[1] + 36
    d.rounded_rectangle([tx, y, tx + pw, y + ph], radius=ph / 2, fill=accent)
    txt = (17, 24, 39) if lum(accent) > 0.3 else (255, 255, 255)
    d.text((tx + 32 - pb[0], y + 18 - pb[1]), pill, font=pf, fill=txt)
    d.text((tx - hb[0], y + ph + 22 - hb[1]), handle, font=hf, fill=(255, 255, 255))
    return img.convert('RGB')


def main():
    out = sys.argv[1]
    only = set(sys.argv[2:])
    chans = gen_all.build()
    for o, n in gen_all.load_renames().items():   # icons are listed under the original names
        if gen_all.slug_of(o) in ICON_SLUG:
            ICON_SLUG[gen_all.slug_of(n)] = ICON_SLUG[gen_all.slug_of(o)]
    seen = {}
    folders = {f.split('-', 1)[1]: f for f in os.listdir(out) if re.match(r'^\d{3}-', f)}
    for c in chans:
        k = seen[c['group']] = seen.get(c['group'], -1) + 1
        if only and c['slug'] not in only:
            continue
        base, accent = palette(c, k)
        d = os.path.join(out, folders[c['slug']], 'branding')
        os.makedirs(d, exist_ok=True)
        logo = make_logo(c, base, accent)
        logo.save(os.path.join(d, 'logo.png'), optimize=True)
        logo.resize((150, 150), Image.LANCZOS).save(os.path.join(d, 'watermark.png'), optimize=True)
        make_banner(c, base, accent, logo).save(os.path.join(d, 'banner.png'), optimize=True)
        print(folders[c['slug']])


if __name__ == '__main__':
    main()
