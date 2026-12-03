"""ffmpeg / ffprobe helpers. YTAUTO_FFMPEG / YTAUTO_FFPROBE point at other binaries if needed."""
from __future__ import annotations

import json
import os
import shutil
import subprocess


class MediaError(RuntimeError):
    pass


def ffmpeg_bin():
    b = os.environ.get('YTAUTO_FFMPEG') or shutil.which('ffmpeg')
    if not b:
        raise MediaError('ffmpeg is not installed. Install it (sudo apt install ffmpeg) or set YTAUTO_FFMPEG to its path.')
    return b


def ffprobe_bin():
    b = os.environ.get('YTAUTO_FFPROBE') or shutil.which('ffprobe')
    if not b:
        f = os.environ.get('YTAUTO_FFMPEG')
        cand = os.path.join(os.path.dirname(f), 'ffprobe') if f else ''
        if cand and os.path.exists(cand):
            return cand
        raise MediaError('ffprobe is not installed (it comes with ffmpeg). Set YTAUTO_FFPROBE to its path.')
    return b


def run(args, what='ffmpeg'):
    p = subprocess.run([ffmpeg_bin(), '-y', '-hide_banner', '-loglevel', 'error'] + list(args),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise MediaError('%s failed: %s' % (what, p.stderr.decode('utf-8', 'replace')[-800:]))


def duration(path):
    p = subprocess.run([ffprobe_bin(), '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', path],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        return float(json.loads(p.stdout)['format']['duration'])
    except (ValueError, KeyError):
        raise MediaError('could not read the length of %s: %s' % (path, p.stderr.decode('utf-8', 'replace')[-300:]))


def probe(path):
    p = subprocess.run([ffprobe_bin(), '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise MediaError('ffprobe failed on %s' % path)
    return json.loads(p.stdout)
