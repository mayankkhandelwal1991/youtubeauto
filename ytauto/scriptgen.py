"""Video scripts written by Claude, one niche-specific prompt per channel.

Output (validated):
  {"content_key": "kebab-case unique id of the topic", "topic": "...",
   "title": "... (<= 90 chars)", "description": "...", "tags": [...],
   "thumbnail_text": "2-5 words",
   "segments": [{"on_screen": "short text for the slide", "voiceover": "what is said"}, ...]}

Provider "template" makes a placeholder script offline (for testing the pipeline with no API key).
"""
from __future__ import annotations

import json
import logging
import random
import re

log = logging.getLogger(__name__)

SCHEMA = {
    'type': 'object',
    'additionalProperties': False,
    'required': ['content_key', 'topic', 'title', 'description', 'tags', 'thumbnail_text', 'segments'],
    'properties': {
        'content_key': {'type': 'string', 'description': 'short kebab-case id for this exact topic, used to avoid repeats'},
        'topic': {'type': 'string'},
        'title': {'type': 'string', 'description': 'YouTube title, at most 90 characters, no hashtags'},
        'description': {'type': 'string', 'description': '2-4 short paragraphs for the YouTube description, no links'},
        'tags': {'type': 'array', 'items': {'type': 'string'}, 'description': '8-15 search tags'},
        'thumbnail_text': {'type': 'string', 'description': '2-5 punchy words for the thumbnail'},
        'segments': {
            'type': 'array',
            'items': {
                'type': 'object',
                'additionalProperties': False,
                'required': ['on_screen', 'voiceover'],
                'properties': {
                    'on_screen': {'type': 'string', 'description': 'text shown on screen, at most 12 words'},
                    'voiceover': {'type': 'string', 'description': 'narration for this segment, 1-3 sentences'},
                },
            },
        },
    },
}

SYSTEM = ('You write scripts for short, faceless YouTube videos made from text slides and a voiceover. '
          'Every fact must be true and well established; if you are not sure of something, leave it out. '
          'Never invent statistics, quotes or sources. Write for the audience and style you are given. '
          'Reply with the JSON object only.')

WORDS_PER_SECOND = 2.5


class ScriptError(RuntimeError):
    pass


def build_prompt(ch, topic=None, avoid_titles=(), avoid_keys=()):
    n = ch.niche
    sc = ch['script']
    secs = int(sc.get('target_seconds') or (45 if ch['format'] == 'shorts' else 240))
    if ch['format'] == 'shorts':
        secs = min(secs, 58)
    words = int(secs * WORDS_PER_SECOND)
    segs = max(4, min(14, secs // 6)) if ch['format'] == 'shorts' else max(8, min(40, secs // 15))
    lines = [
        'Channel: %s (%s niche)' % (ch.cfg.get('title') or ch.name, n['label']),
        'Audience: %s' % n['audience'],
        'Style: %s' % n['style'],
        'Language: %s' % ch['language'],
        'Format: %s, about %d seconds of narration (about %d words in total), in %d segments.' % (
            'vertical YouTube Short' if ch['format'] == 'shorts' else 'horizontal video', secs, words, segs),
        'The first segment is the hook: make the viewer want to stay. The last segment ends with a short, natural call to follow the channel.',
        'Topic: %s' % (topic or 'choose one specific topic within: %s' % ', '.join(ch.topics)),
    ]
    if ch.made_for_kids:
        lines.append('This video is made for children: keep every word child-safe.')
    if sc.get('extra_instructions'):
        lines.append('Channel instructions: %s' % sc['extra_instructions'])
    if avoid_titles:
        lines.append('Do not repeat these recent videos (pick a clearly different topic and angle):\n- ' + '\n- '.join(list(avoid_titles)[-30:]))
    if avoid_keys:
        lines.append('These content_key values are taken: %s' % ', '.join(sorted(avoid_keys)[-80:]))
    return '\n'.join(lines)


def _client():
    import anthropic   # imported here so the rest of the tool works without the SDK
    return anthropic.Anthropic()


def generate_claude(ch, prompt, client=None):
    import anthropic
    client = client or _client()
    sc = ch['script']
    try:
        # anthropic 0.72 (the last release for Python 3.8) has no typed output_config/fallbacks
        # arguments yet, so they go in extra_body. On 1.x they can move to plain keyword arguments.
        resp = client.beta.messages.create(
            model=sc.get('model') or 'claude-opus-5-5',
            max_tokens=16000,
            system=SYSTEM,
            messages=[{'role': 'user', 'content': prompt}],
            betas=['server-side-fallback-2026-07-01'],
            extra_body={
                'fallbacks': 'default',   # on a safety decline, the API retries on a fallback model in the same call
                'output_config': {'effort': sc.get('effort') or 'medium',
                                  'format': {'type': 'json_schema', 'schema': SCHEMA}},
            },
        )
    except anthropic.AuthenticationError as e:
        raise ScriptError('Claude API key missing or invalid (set ANTHROPIC_API_KEY): %s' % e)
    except anthropic.RateLimitError as e:
        raise ScriptError('Claude API rate limit, try again later: %s' % e)
    except anthropic.BadRequestError as e:
        raise ScriptError('Claude API rejected the request: %s' % e)
    except anthropic.APIStatusError as e:
        raise ScriptError('Claude API error %s: %s' % (e.status_code, e))
    except anthropic.APIConnectionError as e:
        raise ScriptError('Could not reach the Claude API: %s' % e)
    if resp.stop_reason == 'refusal':
        raise ScriptError('Claude declined to write this script; try another topic')
    if resp.stop_reason == 'max_tokens':
        raise ScriptError('Script was cut off (max_tokens); lower script.target_seconds')
    text = ''.join(b.text for b in resp.content if getattr(b, 'type', '') == 'text')
    return parse(text)


def parse(text):
    t = text.strip()
    if t.startswith('```'):
        t = re.sub(r'^```\w*\n?|\n?```$', '', t).strip()
    try:
        data = json.loads(t)
    except ValueError as e:
        raise ScriptError('Script is not valid JSON: %s' % e)
    return validate(data)


def validate(d):
    if not isinstance(d, dict):
        raise ScriptError('Script must be a JSON object')
    for k in SCHEMA['required']:
        if k not in d:
            raise ScriptError('Script is missing %r' % k)
    segs = [s for s in d['segments'] if isinstance(s, dict) and str(s.get('voiceover', '')).strip()]
    if len(segs) < 2:
        raise ScriptError('Script needs at least 2 segments with voiceover')
    d['segments'] = [{'on_screen': str(s.get('on_screen') or '').strip(), 'voiceover': str(s['voiceover']).strip()} for s in segs]
    d['title'] = re.sub(r'\s+', ' ', str(d['title'])).strip()[:100]
    d['content_key'] = re.sub(r'[^a-z0-9]+', '-', str(d['content_key']).lower()).strip('-')[:80] or slug(d['title'])
    d['tags'] = [str(x).strip() for x in d['tags'] if str(x).strip()][:30]
    d['thumbnail_text'] = str(d['thumbnail_text']).strip()[:60]
    return d


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:80]


def generate_template(ch, topic=None, avoid_keys=()):
    """Offline placeholder (no AI): proves the render/upload path. Not for real channels."""
    topics = [t for t in ch.topics if slug(t) not in avoid_keys] or list(ch.topics)
    topic = topic or random.choice(topics)
    return validate({
        'content_key': slug(topic), 'topic': topic,
        'title': '%s: quick facts' % topic.capitalize(),
        'description': 'A short video about %s.' % topic,
        'tags': list(ch.niche['tags']),
        'thumbnail_text': topic.upper()[:40],
        'segments': [
            {'on_screen': topic.capitalize(), 'voiceover': 'Here is something about %s.' % topic},
            {'on_screen': 'Placeholder fact one', 'voiceover': 'This is a placeholder script made without AI.'},
            {'on_screen': 'Placeholder fact two', 'voiceover': 'Switch script.provider to claude for real scripts.'},
            {'on_screen': 'Follow for more!', 'voiceover': 'Follow for more.'},
        ]})


def generate(ch, topic=None, avoid_titles=(), avoid_keys=(), client=None, consume=True):
    if ch['script']['provider'] == 'folder':
        from . import inbox
        return inbox.take(ch, consume=consume)
    if ch['script']['provider'] == 'template':
        return generate_template(ch, topic, avoid_keys)
    prompt = build_prompt(ch, topic, avoid_titles, avoid_keys)
    last = None
    for attempt in range(2):     # a repeated topic gets one more try with a firmer note
        s = generate_claude(ch, prompt, client)
        if s['content_key'] not in avoid_keys:
            return s
        last = s
        prompt += '\n\nYour last answer used content_key "%s", which is taken. Choose a different topic.' % s['content_key']
    log.warning('script repeats an earlier topic (%s); using it anyway', last['content_key'])
    return last
