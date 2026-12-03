"""Scripts you write yourself: one file per video in the channel's inbox folder.

Folder: data/inbox/<channel>/ (or script.folder in the channel config). Files are used in name order,
so number them: 001-cats.txt, 002-moon.txt … A file is moved to used/ when a video is made from it
for upload, so it is never posted twice; a file that can't be read is moved to rejected/ and the next one is used. `ytauto inbox <channel>` lists and checks them.

Text format (.txt or .md):

    Title: Why do cats purr?
    Tags: cats, animals, pets
    Thumbnail: WHY DO CATS PURR?
    Description:
    Cats purr when they are happy, but not only then.
    Watch to the end!
    ---
    Why do cats purr?
    Cats purr when they are happy... and sometimes when they are hurt.

    It helps them heal
    Purring vibrates at a frequency that may help bones heal.

    Follow for more!

After the --- line, each block (separated by a blank line) is one slide: its first line is the text
on screen, the lines under it are the voiceover. A block with one line uses it for both.
Title is required; the rest is optional. A .json file in the same shape as AI scripts also works.
"""
from __future__ import annotations

import json
import logging
import os
import re
import shutil

from . import paths

log = logging.getLogger(__name__)

EXTS = ('.txt', '.md', '.json')


class InboxEmpty(RuntimeError):
    """No script waiting: not the video's fault, so a scheduled slot does not use up an attempt."""


class ScriptFileError(ValueError):
    pass


def folder(ch):
    f = ch['script'].get('folder') or ''
    path = os.path.expanduser(f) if f else os.path.join(paths.data_dir('inbox'), ch.name)
    os.makedirs(os.path.join(path, 'used'), exist_ok=True)
    return path


def pending(ch):
    d = folder(ch)
    return sorted(os.path.join(d, f) for f in os.listdir(d)
                  if f.lower().endswith(EXTS) and not f.startswith(('.', '_')) and os.path.isfile(os.path.join(d, f)))


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:80]


def parse_text(text, name='script'):
    text = text.replace('\r\n', '\n').lstrip('﻿')
    head, sep, body = text.partition('\n---')
    if not sep:
        raise ScriptFileError('%s: no "---" line between the header and the slides' % name)
    body = body.split('\n', 1)[1] if '\n' in body else ''
    meta, desc_lines, in_desc = {}, [], False
    for line in head.split('\n'):
        m = re.match(r'^\s*(title|tags|thumbnail|description|topic)\s*:\s*(.*)$', line, re.I)
        if m and not (in_desc and m.group(1).lower() not in ('title', 'tags', 'thumbnail', 'topic')):
            key = m.group(1).lower()
            in_desc = key == 'description'
            if in_desc:
                if m.group(2).strip():
                    desc_lines.append(m.group(2).strip())
            else:
                meta[key] = m.group(2).strip()
        elif in_desc:
            desc_lines.append(line.rstrip())
        elif line.strip():
            raise ScriptFileError('%s: unknown header line %r (use Title:, Tags:, Thumbnail:, Description:)' % (name, line.strip()))
    if not meta.get('title'):
        raise ScriptFileError('%s: "Title:" is missing' % name)
    segs = []
    for block in re.split(r'\n\s*\n', body.strip()):
        lines = [l.strip() for l in block.split('\n') if l.strip()]
        if not lines:
            continue
        on_screen = lines[0]
        voice = ' '.join(lines[1:]) or on_screen
        segs.append({'on_screen': on_screen, 'voiceover': voice})
    if len(segs) < 2:
        raise ScriptFileError('%s: needs at least 2 slides after "---" (separate slides with a blank line)' % name)
    title = meta['title']
    return {'content_key': slug(meta.get('topic') or title), 'topic': meta.get('topic') or title, 'title': title,
            'description': '\n'.join(desc_lines).strip() or title,
            'tags': [t.strip() for t in meta.get('tags', '').split(',') if t.strip()],
            'thumbnail_text': meta.get('thumbnail') or title, 'segments': segs}


def load_file(path):
    from .scriptgen import ScriptError, validate
    name = os.path.basename(path)
    try:
        with open(path, encoding='utf-8') as f:
            raw = f.read()
        if path.lower().endswith('.json'):
            d = json.loads(raw)
            d.setdefault('content_key', slug(d.get('title', name)))
            d.setdefault('topic', d.get('title', ''))
            d.setdefault('description', d.get('title', ''))
            d.setdefault('tags', [])
            d.setdefault('thumbnail_text', d.get('title', ''))
        else:
            d = parse_text(raw, name)
        s = validate(d)
    except (ValueError, ScriptError) as e:   # json errors are ValueErrors
        raise ScriptFileError(str(e) if name in str(e) else '%s: %s' % (name, e))
    s['source_file'] = name
    return s


def take(ch, consume=True):
    """Next script in the inbox. consume=True moves the file to used/ (for an upload)."""
    for path in pending(ch):
        try:
            s = load_file(path)
        except ScriptFileError as e:
            if not consume:
                raise
            # a broken file must not stop the daily posts: set it aside and use the next one
            log.error('[%s] %s; moved to rejected/', ch.name, e)
            _move(path, os.path.join(folder(ch), 'rejected'))
            continue
        if consume:
            _move(path, os.path.join(folder(ch), 'used'))
        return s
    raise InboxEmpty('No scripts waiting for %r. Add files to %s (format: ytauto/inbox.py).' % (ch.name, folder(ch)))


def _move(path, dest_dir):
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, os.path.basename(path))
    root, ext = os.path.splitext(dest)
    n = 2
    while os.path.exists(dest):
        dest = '%s-%d%s' % (root, n, ext)
        n += 1
    shutil.move(path, dest)
    return dest
