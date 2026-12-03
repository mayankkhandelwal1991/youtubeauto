"""Channel registry: one JSON file per channel in config/channels/<name>.json (no secrets in it).

Secrets live elsewhere:
  secrets/<oauth_client>.json   OAuth client downloaded from Google Cloud (type "Desktop app")
  secrets/<name>.token.json     this channel's refresh token (written by `ytauto channel auth`)
"""
from __future__ import annotations

import copy
import os
import re

from . import niches, paths
from .store import read_json, write_json

NAME_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{1,40}$')
PRIVACY = ('public', 'unlisted', 'private')

DEFAULTS = {
    'enabled': True,
    'niche': 'facts',
    'renderer': 'slides',            # slides | kidsquiz
    'format': 'shorts',              # shorts (1080x1920, <= 60 s) | long (1920x1080)
    'language': 'en',
    'oauth_client': 'client_secret', # secrets/<this>.json; channels on the same Google project share its quota
    'upload': {
        'blocked': False,            # True: this channel never uploads (make still works)
        'privacy': 'public',
        'category_id': None,         # None: the niche's category
        'made_for_kids': None,       # None: the niche's setting
        'playlist_id': '',
        'notify_subscribers': True,
        'license': 'youtube',
        'embeddable': True,
    },
    'schedule': {
        'timezone': 'UTC',
        'slots': [],                 # [{"days": "mon-fri", "time": "17:30"}, ...]
        'lead_minutes': 0,           # >0: upload this early as private with publishAt = slot time
        'catch_up_hours': 6,         # a missed slot is still posted within this many hours
        'max_attempts': 3,
    },
    'script': {
        'provider': 'claude',        # claude | folder (your own script files) | template (offline placeholder)
        'folder': '',                # provider folder: where the files are; empty: data/inbox/<channel>
        'model': 'claude-opus-5-5',
        'effort': 'medium',
        'topics': [],                # [] : the niche's topic list
        'extra_instructions': '',
        'target_seconds': 45,
    },
    'voice': {
        'engine': 'none',            # none | espeak | gtts | command
        'voice': '',                 # engine-specific voice name
        'command': '',               # for engine "command": e.g. "piper -m ~/voices/en.onnx -f {out}" (text on stdin)
        'accent': '',                # gtts: Google domain for the accent, e.g. "co.in" (Indian English), "co.uk"; empty: "com"
        'speed': 1.0,
    },
    'video': {
        'palette': None,             # None: the niche's palette
        'font': '',                  # path to a .ttf; empty: DejaVu Sans Bold
        'captions': True,            # show the voiceover as a caption under the headline
        'music': '',                 # path to a background track (looped, mixed quietly); empty: none
        'music_volume': 0.12,
        'watermark': '',             # e.g. "@MyChannel"
    },
    'metadata': {
        'template': 'generic',       # generic | kidsquiz
        'title_suffix': '',
        'description_footer': '',
        'extra_tags': [],
        'hashtags': [],
    },
    'kidsquiz': {                    # only for renderer "kidsquiz"
        'root': '/var/www/html/mayank/MK/kidsQuiz',
        'cats': ['gk', 'animals', 'science', 'space', 'english', 'riddles', 'geography', 'humanbody'],
        'levels': [1, 2, 3, 4, 5, 0],
        'music': 'pop',
        'app_link': 'https://mayankkhandelwal1991.github.io/kidsQuiz/app/',
    },
}


class ChannelError(Exception):
    pass


def _merge(base, over):
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


class Channel:
    def __init__(self, name, raw):
        self.name = name
        self.raw = raw                       # exactly what is in the file
        self.cfg = _merge(DEFAULTS, raw)     # with defaults filled in
        self.niche = niches.get(self.cfg['niche'])

    # convenient resolved values -------------------------------------------------
    def __getitem__(self, k):
        return self.cfg[k]

    @property
    def category_id(self):
        return str(self.cfg['upload'].get('category_id') or self.niche['category_id'])

    @property
    def made_for_kids(self):
        v = self.cfg['upload'].get('made_for_kids')
        return self.niche['made_for_kids'] if v is None else bool(v)

    @property
    def palette(self):
        return self.cfg['video'].get('palette') or self.niche['palette']

    @property
    def topics(self):
        return self.cfg['script'].get('topics') or self.niche['topics']

    @property
    def token_path(self):
        return os.path.join(paths.secrets_dir(), self.name + '.token.json')

    @property
    def client_path(self):
        c = self.cfg['oauth_client']
        return c if os.path.isabs(c) else os.path.join(paths.secrets_dir(), c + '.json')

    @property
    def quota_key(self):
        return os.path.splitext(os.path.basename(self.client_path))[0]

    def validate(self):
        errs = []
        c = self.cfg
        if c['renderer'] not in ('slides', 'kidsquiz'):
            errs.append('renderer must be "slides" or "kidsquiz"')
        if c['format'] not in ('shorts', 'long'):
            errs.append('format must be "shorts" or "long"')
        if c['upload']['privacy'] not in PRIVACY:
            errs.append('upload.privacy must be one of %s' % ', '.join(PRIVACY))
        if c['script']['provider'] not in ('claude', 'folder', 'template'):
            errs.append('script.provider must be "claude", "folder" or "template"')
        if c['voice']['engine'] not in ('none', 'espeak', 'gtts', 'command'):
            errs.append('voice.engine must be none, espeak, gtts or command')
        if c['voice']['engine'] == 'command' and '{out}' not in (c['voice'].get('command') or ''):
            errs.append('voice.command must contain {out}')
        if c['metadata']['template'] not in ('generic', 'kidsquiz'):
            errs.append('metadata.template must be "generic" or "kidsquiz"')
        from .scheduler import parse_slots, zone   # local import: scheduler imports channels
        try:
            zone(c['schedule']['timezone'])
            parse_slots(c['schedule']['slots'])
        except ValueError as e:
            errs.append('schedule: %s' % e)
        if errs:
            raise ChannelError('%s: %s' % (self.name, '; '.join(errs)))
        return self


def path_for(name):
    return os.path.join(paths.channels_dir(), name + '.json')


def load(name):
    raw = read_json(path_for(name))
    if raw is None:
        raise ChannelError('No channel named %r (expected %s)' % (name, path_for(name)))
    try:
        return Channel(name, raw).validate()
    except KeyError as e:
        raise ChannelError('%s: %s' % (name, e.args[0]))


def names():
    d = paths.channels_dir()
    return sorted(f[:-5] for f in os.listdir(d) if f.endswith('.json') and not f.startswith('.'))


def all_channels():
    return [load(n) for n in names()]


def create(name, niche, **over):
    if not NAME_RE.match(name):
        raise ChannelError('Channel name must be 2–41 characters: lowercase letters, digits, - or _')
    if os.path.exists(path_for(name)):
        raise ChannelError('Channel %r already exists' % name)
    niches.get(niche)
    raw = {'title': over.pop('title', name), 'niche': niche}
    raw.update({k: v for k, v in over.items() if v is not None})
    if niche == 'kids_education' and raw.get('renderer') == 'kidsquiz':
        raw.setdefault('metadata', {})['template'] = 'kidsquiz'
    ch = Channel(name, raw).validate()
    write_json(path_for(name), raw)
    return ch


def save(ch):
    write_json(path_for(ch.name), ch.raw)
