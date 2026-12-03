"""Checks whether channel names/handles are already used on YouTube.

    python3 check_names.py names.txt > result.tsv      (one "Name<TAB>Handle" per line; handle optional)

A name counts as taken if:
  - youtube.com/@Handle exists, or
  - a YouTube channel search for the name finds a channel whose title is the same (ignoring case, spaces and
    punctuation), or one contains the other.
Output: name, handle, status (free/taken), reason.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)', 'Accept-Language': 'en'}


def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
                return r.status, r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, ''
            if attempt == 2:
                raise
        except Exception:
            if attempt == 2:
                raise
        time.sleep(3 * (attempt + 1))


def handle_taken(h):
    return get('https://www.youtube.com/@' + urllib.parse.quote(h))[0] != 404


def channel_titles(name):
    q = urllib.parse.urlencode({'search_query': name, 'sp': 'EgIQAg=='})   # sp: channels only
    _, html = get('https://www.youtube.com/results?' + q)
    titles = set(json.loads('"%s"' % t) for t in re.findall(r'"content":"((?:[^"\\]|\\.){1,80})"', html))
    handles = set(re.findall(r'"canonicalBaseUrl":"/@([^"]+)"', html))
    return titles, handles


def check(name, handle=''):
    handle = handle or re.sub(r'[^A-Za-z0-9]', '', name)
    n = norm(name)
    if handle_taken(handle):
        return 'taken', 'handle @%s exists' % handle
    titles, handles = channel_titles(name)
    for h in handles:
        if norm(h) == norm(handle):
            return 'taken', 'handle @%s exists' % h
    for t in titles:
        tn = norm(t)
        if len(tn) < 4:
            continue
        if tn == n or (len(tn) >= 8 and (n in tn or tn in n)):
            return 'taken', 'channel "%s"' % t
    return 'free', ''


def main():
    for line in open(sys.argv[1], encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        name, _, handle = line.partition('\t')
        try:
            st, why = check(name, handle)
        except Exception as e:   # noqa: BLE001
            st, why = 'error', str(e)
        print('%s\t%s\t%s\t%s' % (name, handle, st, why), flush=True)
        time.sleep(1.0)


if __name__ == '__main__':
    main()
