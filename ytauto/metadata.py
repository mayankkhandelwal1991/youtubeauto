"""Title, description and tags for an upload.

Two templates:
  generic   from the AI script (any niche)
  kidsquiz  kidsQuiz tools/social/daily_post.py yt_meta(), unchanged in behaviour, with the
            app link and hashtags taken from the channel config instead of constants
"""
from __future__ import annotations

import random
import re

TITLE_MAX = 100
DESC_MAX = 4900
TAGS_MAX_CHARS = 480   # YouTube allows 500 characters of tags in total


def _fit_tags(tags):
    seen, out = set(), []
    for t in tags:
        t = re.sub(r'[<>,]', '', str(t)).strip()
        if t and t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    while out and len(','.join(out)) > TAGS_MAX_CHARS:
        out.pop()
    return out


def _hashtag(s):
    return '#' + re.sub(r'\W', '', s.title())


def generic(ch, script):
    m = ch['metadata']
    title = script['title']
    suffix = m.get('title_suffix') or ''
    if ch['format'] == 'shorts' and '#shorts' not in (title + suffix).lower():
        suffix = (suffix + ' #shorts').strip()
    if suffix:
        title = title[:TITLE_MAX - len(suffix) - 1].rstrip() + ' ' + suffix
    hashtags = list(m.get('hashtags') or []) or [_hashtag(t) for t in ch.niche['tags'][:3]]
    if ch['format'] == 'shorts' and '#shorts' not in [h.lower() for h in hashtags]:
        hashtags.insert(0, '#shorts')
    parts = [script['description'].strip()]
    if m.get('description_footer'):
        parts.append(m['description_footer'].strip())
    parts.append(' '.join(h if h.startswith('#') else '#' + h for h in hashtags))
    desc = '\n\n'.join(p for p in parts if p)
    tags = _fit_tags(list(script.get('tags') or []) + list(m.get('extra_tags') or []) + list(ch.niche['tags']))
    return {'title': title[:TITLE_MAX], 'description': desc[:DESC_MAX], 'tags': tags}


CAT_NAME = {'animals': 'Animals', 'brainteasers': 'Brain teaser', 'capitals': 'Capitals', 'computers': 'Computer', 'english': 'English',
            'geography': 'Geography', 'gk': 'GK', 'hindi': 'Hindi', 'history': 'History', 'humanbody': 'Human body', 'inventions': 'Inventions',
            'plants': 'Plants', 'riddles': 'Riddle', 'science': 'Science', 'space': 'Space', 'sports': 'Sports'}


def kidsquiz(ch, info):
    """Ported from daily_post.yt_meta(). The answer is never in the title."""
    cat, lvl, code = CAT_NAME.get(info['cat'], info['cat'].title()), info['levelName'], info['code']
    q = re.sub(r'\s+', ' ', info.get('question') or '').strip()
    k = sum(map(ord, code))
    hooks = ['Can your kid answer this? 🤔', 'Only smart kids get this! 🤓', 'Beat the 5-second timer! ⏰',
             'Quiz time! Are you ready? 🧠', 'Wait for the answer… 👀']
    if q and len(q) <= 64 and k % 2 == 0:
        title = '%s 🤔 %s %s Quiz #shorts' % (q, lvl, cat)
    else:
        title = '%s %s Quiz for %s #shorts' % (hooks[k % len(hooks)], cat, lvl)
    if len(title) > TITLE_MAX:
        title = '%s %s Quiz for %s #shorts' % (hooks[k % len(hooks)], cat, lvl)
    ol = list(info.get('options') or [])
    random.Random(code).shuffle(ol)
    opts = '\n'.join('%s) %s' % ('ABCD'[i], o) for i, o in enumerate(ol))
    link = ch['kidsquiz']['app_link'] + '?s=yt&m=short&p=' + code
    tagcat = re.sub(r'\W', '', cat)
    desc = ('❓ %s\n\n%s\n\n⏰ Think fast! The answer is at the end of the video.\n'
            '🧠 %s quiz for %s kids. New quiz every day: follow for tomorrow’s question!\n\n'
            '📲 Kids Game Quiz – free learning app for LKG to Class 5: 1000s of quizzes, stories, rhymes, Olympiad papers and 50+ games.\n'
            'Search "Kids Quiz" on Google Play or open: %s\n\n'
            '🔒 No chat, no real money, child-safe ads.\n\n'
            '#shorts #kidsquiz #%sQuiz #GKQuiz #QuizForKids #KidsLearning #%s') % (
        q, opts, cat, lvl, link, tagcat, re.sub(r'\W', '', lvl))
    tags = ['kids quiz', 'quiz for kids', 'gk quiz for kids', 'general knowledge for kids', cat.lower() + ' quiz', cat.lower() + ' quiz for kids',
            lvl.lower() + ' quiz', lvl.lower() + ' gk', 'cbse ' + lvl.lower(), 'quiz with answers', 'kids game quiz', 'kids learning',
            'educational videos for kids', 'learning app for kids', 'brain teasers for kids', 'lkg ukg', 'class 1 to 5', 'quiz shorts', 'shorts']
    while len(','.join(tags)) > TAGS_MAX_CHARS:
        tags.pop()
    return {'title': title[:TITLE_MAX], 'description': desc[:DESC_MAX], 'tags': tags}
