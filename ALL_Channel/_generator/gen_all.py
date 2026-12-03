"""Writes ALL_Channel/: 100 channel folders (setup text, ytauto config, scripts or video ideas) + README index."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen_data import CH as RICH, TZ   # noqa: E402  the first 10, with written scripts

OUT = sys.argv[1]
PROJECT = os.path.dirname(os.path.abspath(OUT))

GROUPS = {   # category, category_id, colour, icon, hashtags
 'office':     ('Comedy', '23', '#0EA5E9', 'a teacup and a laptop', ['#shorts', '#officecomedy', '#officelife']),
 'cricket':    ('Sports', '17', '#15803D', 'a cricket bat and ball', ['#shorts', '#cricket', '#cricketfacts']),
 'movies':     ('Film & Animation', '1', '#B91C1C', 'a film clapperboard', ['#shorts', '#movies', '#filmfacts']),
 'dance':      ('Entertainment', '24', '#DB2777', 'a dancing figure', ['#shorts', '#dance', '#dancetutorial']),
 'comedy':     ('Comedy', '23', '#F59E0B', 'a laughing face', ['#shorts', '#comedy', '#funny']),
 'cooking':    ('Howto & Style', '26', '#EA580C', 'a cooking pot', ['#shorts', '#cooking', '#recipe']),
 'finance':    ('Education', '27', '#047857', 'a rupee coin', ['#shorts', '#money', '#personalfinance']),
 'health':     ('Howto & Style', '26', '#0891B2', 'a heart with a pulse line', ['#shorts', '#health', '#fitness']),
 'travel':     ('Travel & Events', '19', '#0284C7', 'a map pin', ['#shorts', '#travel', '#india']),
 'gaming':     ('Gaming', '20', '#7C3AED', 'a game controller', ['#shorts', '#gaming', '#gamer']),
 'study':      ('Education', '27', '#1D4ED8', 'an open book', ['#shorts', '#education', '#study']),
 'english':    ('Education', '27', '#4338CA', 'a speech bubble with "Aa"', ['#shorts', '#english', '#learnenglish']),
 'stories':    ('Entertainment', '24', '#9333EA', 'an open storybook', ['#shorts', '#kahani', '#stories']),
 'devotional': ('Education', '27', '#C2410C', 'a diya lamp', ['#shorts', '#india', '#culture']),
 'mystery':    ('Education', '27', '#334155', 'a magnifying glass', ['#shorts', '#mystery', '#facts']),
 'auto':       ('Autos & Vehicles', '2', '#DC2626', 'a car', ['#shorts', '#cars', '#carfacts']),
}
GROUP_TITLE = {'office': 'Office comedy & career', 'cricket': 'Cricket', 'movies': 'Movies & cinema', 'dance': 'Dance',
               'comedy': 'Stand-up & comedy', 'cooking': 'Cooking & food', 'finance': 'Money', 'health': 'Health & fitness',
               'travel': 'Travel', 'gaming': 'Gaming', 'study': 'Study & GK', 'english': 'Learn English',
               'stories': 'Stories & kahaniyan', 'devotional': 'Culture & festivals', 'mystery': 'Mysteries & myths',
               'auto': 'Cars', 'core': 'Facts, science & learning'}
TIMES = ['07:00', '08:30', '10:00', '11:30', '13:00', '14:30', '16:00', '17:30', '19:00', '20:00', '21:00', '22:00']
HINGLISH = ('Write everything in Hinglish: Hindi in Roman (English) letters, simple everyday words, '
            'the way people talk. No Devanagari script.')
GENRE_NOTE = {
 'office': 'Light, relatable workplace humour. No real companies or people, nothing mean or offensive.',
 'comedy': 'Clean, family-friendly humour. No real people, no insults about religion, caste, gender or region.',
 'stories': 'Tell one short complete story with a clear ending.',
 'devotional': 'Tell the story respectfully, as it is traditionally told. Do not mock any belief.',
 'finance': 'General education only, not investment or tax advice. Say rules can change.',
 'health': 'Well-established, general advice only. Not medical advice; suggest seeing a doctor for problems.',
 'cricket': 'Only well-known, verifiable facts and records; say "as of" a year for records that can change.',
 'movies': 'Only well-known, verifiable facts. No spoilers. No copyrighted dialogue or lyrics.',
}


def time12(t):
    h, m = map(int, t.split(':'))
    return '%d:%02d %s' % ((h - 1) % 12 + 1, m, 'AM' if h < 12 else 'PM')


def handle_of(name):
    words = re.findall(r"[A-Za-z0-9']+", name)
    return ''.join(w[0].upper() + w[1:] for w in words).replace("'", '')[:30]


def load_renames():
    """old name -> new name, for names already used on YouTube (see check_names.py)."""
    m = {}
    for line in open(os.path.join(HERE, 'renames_final.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        old, new = line.rstrip('\n').split('\t')
        m[old] = new
    return m


def apply_rename(c, renames):
    new = renames.get(c['name'])
    if not new:
        return c
    c = dict(c, name=new, slug=slug_of(new), handle=handle_of(new))
    c['alt'] = [c['handle'][:28] + 'HQ', c['handle'][:28] + 'TV']
    return c


def slug_of(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace("'", '')).strip('-')


def load_more():
    out = []
    for line in open(os.path.join(HERE, 'channels_more.txt'), encoding='utf-8'):
        if not line.strip() or line.startswith('#'):
            continue
        p = line.rstrip('\n').split('|')
        assert len(p) == 11, line
        group, name, niche, lang, prod, kids, tagline, about, kw, pls, ideas = p
        out.append(dict(group=group, name=name, niche=niche, lang=lang, prod=prod, kids=kids == '1', tagline=tagline,
                        about=about, keywords=kw, playlists=pls.split(';'), ideas=ideas.split(';')))
    return out


def build():
    chans = []
    renames = load_renames()
    for c in RICH:
        old_ini = ''.join(w[0] for w in re.findall(r"[A-Za-z0-9']+", c['name'])).upper()[:3]
        c = apply_rename(dict(c), renames)
        initials = ''.join(w[0] for w in re.findall(r"[A-Za-z0-9']+", c['name'])).upper()[:3]
        c['banner'] = '%s  |  %s  |  New Short daily %s' % (c['name'].upper(), c['tagline'], time12(c['time']))
        c['logo'] = c['logo'].replace('"%s"' % old_ini, '"%s"' % initials)
        c.update(group='core', lang='en', prod='auto', kids=c.get('kids', False),
                 category_id=c.get('category_id') or {'Education': '27', 'Science & Technology': '28',
                                                       'People & Blogs': '22', 'Entertainment': '24'}[c['category']])
        chans.append(c)
    for i, c in enumerate(load_more()):
        c = apply_rename(c, renames)
        cat, cid, colour, icon, tags = GROUPS[c['group']]
        if c['kids']:
            cat, cid, tags = 'Education', '27', ['#kidslearning', '#kids']
        name = c['name']
        h = handle_of(name)
        c.update(slug=slug_of(name), handle=h, alt=[(h[:28] + 'HQ'), (h[:28] + 'TV')], category=cat, category_id=cid,
                 hashtags=tags, time=TIMES[i % len(TIMES)])
        hi = c['lang'] == 'hinglish'
        if c['prod'] == 'film':
            when = 'New videos every week.'
        else:
            when = ('Roz naya video, %s (IST).' if hi else 'New Short every day at %s (IST).') % time12(c['time'])
        if c['kids']:
            cta = 'Made for kids.'
        else:
            cta = ('Subscribe karein aur comment mein batayein agla video kis par chahiye.' if hi else
                   'Subscribe, and tell us in the comments what we should make next.')
        c['desc'] = '%s\n\n%s\n\n%s\n%s' % (c['tagline'], c['about'], when, cta)
        c['keywords'] = c['keywords'] + (', hindi, hinglish' if hi else '') + ', shorts'
        initials = ''.join(w[0] for w in re.findall(r"[A-Za-z0-9']+", name)).upper()[:3]
        c['logo'] = 'The letters "%s" in bold white next to %s, on a %s circle.' % (initials, icon, colour)
        c['banner'] = '%s  |  %s  |  %s' % (name.upper(), c['tagline'], 'New videos every week' if c['prod'] == 'film'
                                            else 'New Short daily %s' % time12(c['time']))
        c['colors'] = '%s, white, near-black #111827' % colour
        chans.append(c)
    assert len(chans) == 100, len(chans)
    for key in ('slug', 'handle'):
        seen = [c[key].lower() for c in chans]
        assert len(set(seen)) == 100, [s for s in seen if seen.count(s) > 1]
    return chans


def script_text(s):
    fname, title, tags, thumb, desc, slides = s
    blocks = ['%s\n%s' % (a, b) if a != b else a for a, b in slides]
    return 'Title: %s\nTags: %s\nThumbnail: %s\nDescription:\n%s\n---\n%s\n' % (title, tags, thumb, desc, '\n\n'.join(blocks))


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def config(c, folder):
    film = c['prod'] == 'film'
    cfg = {
        'title': c['name'], 'niche': c['niche'], 'format': 'shorts', 'language': 'hi' if c['lang'] == 'hinglish' else 'en',
        'oauth_client': c['slug'],   # one Google Cloud project per channel: its own upload quota
        'upload': {'privacy': 'public', 'category_id': c['category_id']},
        'schedule': {'timezone': TZ, 'slots': [] if film else [{'days': 'daily', 'time': c['time']}],
                     'lead_minutes': 120, 'catch_up_hours': 12, 'max_attempts': 3},
        'voice': {'engine': 'gtts', 'voice': 'hi' if c['lang'] == 'hinglish' else 'en', 'accent': 'co.in', 'speed': 1.0},
        'video': {'watermark': '@' + c['handle']},
        'metadata': {'description_footer': c['tagline'], 'hashtags': c['hashtags']},
    }
    if c.get('scripts'):
        cfg['script'] = {'provider': 'folder', 'folder': os.path.join(os.path.abspath(OUT), folder, 'scripts')}
    else:
        extra = ' '.join(x for x in (HINGLISH if c['lang'] == 'hinglish' else '', GENRE_NOTE.get(c['group'], ''),
                                     'Channel: %s. %s' % (c['name'], c['tagline'])) if x)
        cfg['script'] = {'provider': 'claude', 'topics': c['ideas'], 'extra_instructions': extra, 'target_seconds': 40}
    if c['kids']:
        cfg['upload']['made_for_kids'] = True
    return cfg


def channel_md(c, n, folder):
    film = c['prod'] == 'film'
    kids_note = ('\n> **Made for kids.** In YouTube Studio → Settings → Channel → Advanced settings, choose "Yes, set this '
                 'channel as made for kids". YouTube turns off comments and personalised ads on kids content (COPPA).\n'
                 if c['kids'] else '')
    lang_note = ('\n> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. '
                 'For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.\n'
                 if c['lang'] == 'hinglish' else '')
    if film:
        posts = 'You film these videos (ytauto can\'t make them); aim for 3–5 a week'
        make = """This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload %(slug)s my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T%(time)s
```""" % c
        videos = '## 8. Video ideas to film\n\n' + '\n'.join('%d. %s' % (i, x) for i, x in enumerate(c['ideas'], 1))
    else:
        posts = 'Every day at %s IST (Shorts, made by ytauto)' % time12(c['time'])
        make = """```sh
bin/ytauto %s %s        # %s
bin/ytauto make %s           # preview video, no upload
```""" % ((('inbox', c['slug'], 'checks the scripts in scripts/') if c.get('scripts')
           else ('script', c['slug'], 'Claude writes a script: read it')) + (c['slug'],))
        if c.get('scripts'):
            videos = ('## 8. First videos\n\nReady-to-post scripts are in [scripts/](scripts/), used in name order. Add more '
                      '(`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, '
                      'the channel waits. To let Claude write them instead, set `"provider": "claude"`.')
        else:
            videos = ('## 8. Video topics\n\nClaude writes each script from these topics (they are in the config as '
                      '`script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. '
                      'Add more topics any time.\n\n' + '\n'.join('%d. %s' % (i, x) for i, x in enumerate(c['ideas'], 1)))
    pl = '\n'.join('- %s' % p for p in c['playlists'])
    return """# %(n)d. %(name)s

%(tagline)s

| | |
|---|---|
| **Channel name** | %(name)s |
| **Handle** | @%(handle)s (checked free on YouTube 2026-12-03; backups: %(alt)s) |
| **Group** | %(gtitle)s |
| **Language** | %(langname)s |
| **Category** | %(category)s |
| **Google Cloud project** | `yt-%(slug)s` |
| **Posts** | %(posts)s |
| **ytauto name** | `%(slug)s` |
%(kids_note)s%(lang_note)s
## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **%(name)s**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
%(desc)s
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
%(keywords)s
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: %(colors)s

## 5. Playlists to create

%(pl)s

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **%(category)s**, language **%(langyt)s**, visibility **Public**%(kids_default)s.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-%(slug)s`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/%(slug)s.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **%(name)s** in the channel list):
   ```sh
   cp ALL_Channel/%(folder)s/ytauto-channel.json config/channels/%(slug)s.json
   bin/ytauto channel auth %(slug)s --manual
   ```
3. Try it:
%(make)s

%(videos)s
""" % dict(c, n=n, folder=folder, alt=', '.join('@' + a for a in c['alt']), kids_note=kids_note, lang_note=lang_note,
           pl=pl, posts=posts, make=make, videos=videos, gtitle=GROUP_TITLE[c['group']],
           langname='Hinglish (Hindi in Roman letters)' if c['lang'] == 'hinglish' else 'English',
           langyt='Hindi' if c['lang'] == 'hinglish' else 'English',
           kids_default=', audience **Made for kids**' if c['kids'] else '')


def main():
    chans = build()
    rows = {}
    order = []
    for n, c in enumerate(chans, 1):
        folder = '%03d-%s' % (n, c['slug'])
        base = os.path.join(OUT, folder)
        write(os.path.join(base, 'ytauto-channel.json'), json.dumps(config(c, folder), indent=2, ensure_ascii=False) + '\n')
        for s in c.get('scripts') or []:
            if os.path.exists(os.path.join(base, 'scripts', 'used', s[0] + '.txt')):
                continue   # already posted: never put it back in the inbox
            write(os.path.join(base, 'scripts', s[0] + '.txt'), script_text(s))
        write(os.path.join(base, 'CHANNEL.md'), channel_md(c, n, folder))
        g = c['group']
        if g not in rows:
            rows[g] = []
            order.append(g)
        rows[g].append('| %d | [%s](%s/CHANNEL.md) | @%s | %s | %s | %s |' % (
            n, c['name'], folder, c['handle'], 'Hinglish' if c['lang'] == 'hinglish' else 'English',
            'you film' if c['prod'] == 'film' else 'ytauto', 'weekly' if c['prod'] == 'film' else 'daily ' + time12(c['time'])))
    film = sum(c['prod'] == 'film' for c in chans)
    sections = '\n\n'.join('### %s\n\n| # | Channel | Handle | Language | Videos made by | Posts |\n|---|---|---|---|---|---|\n%s'
                           % (GROUP_TITLE[g], '\n'.join(rows[g])) for g in order)
    index = """# All 100 channels

Every channel here is an original name and brand in a popular genre. None copies an existing channel.
Each one has its own folder with:

- `CHANNEL.md`: what to type into YouTube when you create it (name, handle, description, keywords, branding,
  playlists, upload defaults), how to connect it to ytauto, and its first videos or video topics.
- `ytauto-channel.json`: its ytauto config. Copy it to `config/channels/<name>.json`.
- `scripts/` (channels 1–10 only): three ready-to-post videos.
- `branding/`: `logo.png` (800×800), `banner.png` (2560×1440) and `watermark.png` (150×150), ready to upload.

**Names were checked on YouTube on 2026-12-03:** for every channel, no handle and no channel title matched.
67 of the first-choice names were already taken and were replaced; the old→new list is in
[_generator/renames_final.tsv](_generator/renames_final.tsv). Someone can still take a name before you do, so
create the channels soon. To check again: `python3 _generator/check_names.py names.tsv` (lines of `Name<TAB>Handle`).

%(auto)d channels are made automatically by ytauto (text slides + voice). %(film)d need real footage (dance, cooking,
fitness, gameplay, stand-up sets): you film them and upload with `bin/ytauto upload`.

## Before you start: read this

- **Going slowly is safer.** YouTube's spam policy covers many channels from one person posting repetitive,
  automated content. It can terminate them, and a terminated channel can take your other channels on the same
  account with it. Start with about 10 channels. Make sure each has a real audience and is reviewed by you, then add more.
- **No reused footage.** Do not use match highlights, film clips, songs or other channels' videos. That brings
  copyright strikes, and 3 strikes delete a channel. Cricket and movie channels here are facts, history and explainers only.
- **Google limits.** One Google account can own up to 100 channels, but Google may slow down or verify
  bulk creation. Google Cloud also limits how many projects one account can create (often around 10–30). Request more under
  *IAM & Admin → Quotas*, or share one project between a few low-volume channels: each project allows about 6 uploads a day.
- **Review scripts** with `bin/ytauto script <name>` before a channel runs unattended. Kids channels (marked made for
  kids) must stay that way.
- **Channels 1–10 are set up** in `config/channels/`, with a week of scripts each. See [FIRST_10.md](FIRST_10.md).
  Channels whose scripts Claude writes need `ANTHROPIC_API_KEY` in `.env`.

## Order of work

1. Create the channels on YouTube (sections 1–6 of each `CHANNEL.md`). Check each handle is free; alternatives are listed.
2. Make the profile pictures and banners.
3. One Google Cloud project per channel → `~/.config/ytauto/secrets/<name>.json` (`bin/ytauto doctor` shows the path).
   Each project gets its own quota of about 6 uploads a day.
4. Copy the configs, sign in each channel, run `bin/ytauto doctor`.

## Channels

%(sections)s
""" % dict(auto=100 - film, film=film, sections=sections)
    write(os.path.join(OUT, 'README.md'), index)
    print('wrote %d channels to %s (%d film)' % (len(chans), OUT, film))


if __name__ == "__main__":
    main()
