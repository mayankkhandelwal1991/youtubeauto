"""Faceless video from a script: one text slide per segment + voiceover (+ optional music) -> H.264/AAC MP4.

Pillow draws the slides, ffmpeg makes one clip per segment, joins them and mixes the music.
Output matches what daily_post.py produced: H.264 yuv420p, 30 fps, AAC 48 kHz, faststart.
"""
from __future__ import annotations

import logging
import os
import re

from PIL import Image, ImageDraw, ImageFont

from .. import media, tts

log = logging.getLogger(__name__)

SIZES = {'shorts': (1080, 1920), 'long': (1920, 1080)}
THUMB = (1280, 720)
FONT_FALLBACKS = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
                  '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf',
                  '/Library/Fonts/Arial Bold.ttf']
PAD_SECONDS = 0.35        # silence after each segment's voice
SHORTS_MAX = 180          # YouTube counts vertical videos up to 3 minutes as Shorts
VIDEO_ARGS = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30']
AUDIO_ARGS = ['-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2']


def _font(path, size):
    for p in ([path] if path else []) + FONT_FALLBACKS:
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _hex(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _text_w(draw, text, font):
    if hasattr(draw, 'textbbox'):
        b = draw.textbbox((0, 0), text, font=font)
        return b[2] - b[0]
    return draw.textsize(text, font=font)[0]


def wrap(draw, text, font, width):
    lines, cur = [], ''
    for word in text.split():
        trial = (cur + ' ' + word).strip()
        if cur and _text_w(draw, trial, font) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def _fit(draw, text, font_path, box_w, box_h, start, minimum=28):
    """Largest font size (from `start` down) at which the wrapped text fits the box."""
    size = start
    while True:
        font = _font(font_path, size)
        lines = wrap(draw, text, font, box_w)
        line_h = int(size * 1.25)
        if (len(lines) * line_h <= box_h and all(_text_w(draw, l, font) <= box_w for l in lines)) or size <= minimum:
            return font, lines, line_h
        size -= 4


def _gradient(size, top, bottom):
    w, h = size
    base = Image.new('RGB', (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        base.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return base.resize((w, h))


def _lum(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def _plain(s):
    """Text without case, spaces or punctuation: "Green, Blue" and "Green. Blue." are the same line."""
    return re.sub(r'\W+', '', s.lower())


def draw_slide(path, text, size, palette, index, total, font_path='', watermark='', big=False, caption=''):
    pal = [_hex(c) for c in palette] or [(30, 30, 30), (90, 90, 90)]
    top = pal[0]
    accent = pal[1 + index % max(1, len(pal) - 1)] if len(pal) > 1 else pal[0]
    bottom = tuple(int(a * 0.55 + b * 0.45) for a, b in zip(top, accent))
    img = _gradient(size, top, bottom)
    d = ImageDraw.Draw(img)
    w, h = size
    fg = (255, 255, 255) if _lum(tuple((a + b) / 2 for a, b in zip(top, bottom))) < 150 else (20, 20, 20)
    margin = int(w * 0.09)
    caption = (caption or '').strip()
    if caption and _plain(caption) != _plain(text or ''):
        # headline in the upper half, the spoken line as a caption under it (Shorts are often watched muted);
        # both stay above the bottom ~20% where YouTube draws its own title and buttons
        head_top, head_h = int(h * (0.16 if w < h else 0.08)), int(h * (0.30 if w < h else 0.34))
        cap_top, cap_h = head_top + head_h + int(h * 0.03), int(h * (0.30 if w < h else 0.40))
    else:
        caption = ''
        head_h = int(h * (0.55 if w < h else 0.6))
        head_top = (h - head_h) // 2
    box_w = w - 2 * margin
    start = int(w * (0.12 if big else 0.085))
    font, lines, line_h = _fit(d, text or ' ', font_path, box_w, head_h, start)
    y = head_top + (head_h - len(lines) * line_h) // 2 if not caption else head_top + head_h - len(lines) * line_h
    shadow = (0, 0, 0) if fg[0] > 128 else (255, 255, 255)
    for line in lines:
        x = (w - _text_w(d, line, font)) // 2
        d.text((x + 3, y + 3), line, font=font, fill=shadow)
        d.text((x, y), line, font=font, fill=fg)
        y += line_h
    if caption:
        pad = int(w * 0.04)
        cfont, clines, cline_h = _fit(d, caption, font_path, box_w - 2 * pad, cap_h - 2 * pad, int(w * 0.058), 24)
        ch_ = len(clines) * cline_h
        overlay = Image.new('RGBA', size, (0, 0, 0, 0))
        ImageDraw.Draw(overlay).rounded_rectangle([margin, cap_top, w - margin, cap_top + ch_ + 2 * pad],
                                                  radius=int(w * 0.03), fill=(0, 0, 0, 120))
        img = Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB')
        d = ImageDraw.Draw(img)
        cy = cap_top + pad
        for line in clines:
            d.text(((w - _text_w(d, line, cfont)) // 2, cy), line, font=cfont, fill=(255, 255, 255))
            cy += cline_h
    if total > 1:   # progress bar
        bar_y = int(h * 0.93) if w < h else int(h * 0.95)
        d.rectangle([margin, bar_y, w - margin, bar_y + 10], fill=tuple(int(c * 0.6) for c in top))
        d.rectangle([margin, bar_y, margin + int((w - 2 * margin) * (index + 1) / total), bar_y + 10], fill=accent)
    if watermark:
        wf = _font(font_path, int(w * 0.035))
        d.text(((w - _text_w(d, watermark, wf)) // 2, int(h * 0.05)), watermark, font=wf, fill=fg)
    img.save(path)
    return path


def make_thumbnail(path, text, palette, font_path=''):
    draw_slide(path + '.png', text, THUMB, palette, 0, 1, font_path, big=True)
    Image.open(path + '.png').convert('RGB').save(path, 'JPEG', quality=90)
    os.unlink(path + '.png')
    return path


def render(ch, script, workdir):
    size = SIZES[ch['format']]
    v = ch['video']
    font = v.get('font') or ''
    segs = script['segments']
    clips = []
    total_s = 0.0
    for i, seg in enumerate(segs):
        base = os.path.join(workdir, 'seg%02d' % i)
        slide = draw_slide(base + '.png', seg['on_screen'] or seg['voiceover'], size, ch.palette, i, len(segs),
                           font, v.get('watermark') or '',
                           caption=seg['voiceover'] if v.get('captions', True) else '')
        audio, secs = tts.synth(ch['voice'], seg['voiceover'], base + '-voice', ch['language'])
        dur = secs + PAD_SECONDS
        total_s += dur
        clip = base + '.mp4'
        fade = 'fade=t=in:st=0:d=0.2,fade=t=out:st=%.3f:d=0.2' % max(0.0, dur - 0.2)
        args = ['-loop', '1', '-framerate', '30', '-t', '%.3f' % dur, '-i', slide]
        if audio:
            args += ['-i', audio, '-filter_complex', '[1:a]apad,atrim=0:%.3f,aresample=48000[a];[0:v]%s[v]' % (dur, fade),
                     '-map', '[v]', '-map', '[a]']
        else:
            args += ['-f', 'lavfi', '-t', '%.3f' % dur, '-i', 'anullsrc=r=48000:cl=stereo', '-vf', fade, '-map', '0:v', '-map', '1:a']
        media.run(args + VIDEO_ARGS + AUDIO_ARGS + ['-t', '%.3f' % dur, clip], 'segment %d' % (i + 1))
        clips.append(clip)
    if ch['format'] == 'shorts' and total_s > SHORTS_MAX:
        log.warning('video is %.0f s; YouTube only treats vertical videos up to %d s as Shorts', total_s, SHORTS_MAX)
    lst = os.path.join(workdir, 'clips.txt')
    with open(lst, 'w') as f:
        f.writelines("file '%s'\n" % os.path.basename(c) for c in clips)
    joined = os.path.join(workdir, 'joined.mp4')
    media.run(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], 'join')
    out = os.path.join(workdir, 'video.mp4')
    music = v.get('music') or ''
    if music and os.path.exists(music):
        vol = float(v.get('music_volume') or 0.12)
        media.run(['-i', joined, '-stream_loop', '-1', '-i', music, '-filter_complex',
                   '[1:a]volume=%.3f,aresample=48000[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]' % vol,
                   '-map', '0:v', '-map', '[a]', '-c:v', 'copy'] + AUDIO_ARGS + ['-movflags', '+faststart', out], 'music')
    else:
        if music:
            log.warning('music file not found: %s (no music used)', music)
        media.run(['-i', joined, '-c', 'copy', '-movflags', '+faststart', out], 'finish')
    thumb = make_thumbnail(os.path.join(workdir, 'thumbnail.jpg'), script.get('thumbnail_text') or script['title'],
                           ch.palette, font)
    for c in clips:
        os.unlink(c)
    os.unlink(joined)
    return {'video': out, 'thumbnail': thumb, 'seconds': round(total_s, 1)}
