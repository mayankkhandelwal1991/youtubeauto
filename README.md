# YouTubeAuto (`ytauto`)

Posts videos to several YouTube channels on a schedule. Each channel has its own niche, sign-in, posting times and look.

```
cron (every 10 min) → ytauto run-due
   for each channel with a slot due:
     script    Claude writes it (niche prompt, JSON schema; avoids repeats)   ─┐
               or the next file you wrote in the channel's inbox folder        │ saved per job, so a
     video     slides renderer: text slides + voice + music → MP4              │ retry continues where
               kidsquiz renderer: kidsQuiz Studio Reel (headless Chrome)       │ it stopped
     upload    chunked resumable upload, thumbnail, playlist, publishAt       ─┘
     history   data/history/<channel>.json (no double posts, no repeated topics)
```

See [AUDIT.md](AUDIT.md) for what was reused from kidsQuiz. `kidsQuiz/tools/social/daily_post.py` is **not changed** and keeps working.

## Setup

1. **Python environment** (already created in `.venv`):
   ```sh
   python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
   ```
   Run everything through `bin/ytauto`, which uses the venv.
2. **ffmpeg** (required for every video): `sudo apt install ffmpeg`. Optional offline voice: `sudo apt install espeak-ng`.
3. **Keep secrets out of the web root.** This folder is under `/var/www/html`. Set
   `YTAUTO_SECRETS=~/.config/ytauto/secrets` in `.env` so OAuth clients and tokens live there; `secrets/`, `data/` and
   `config/` also have `Require all denied` `.htaccess` files, but those only work if Apache allows overrides.
   Moving the whole project out of `/var/www/html` is better still.
4. **Claude API key** for scripts: `cp .env.example .env && chmod 600 .env`, then set `ANTHROPIC_API_KEY`.
5. **Google Cloud**: in a project, enable *YouTube Data API v3*. Configure the OAuth consent screen and set it to
   **In production**. In "Testing", refresh tokens expire after 7 days and every channel stops posting.
   Create an OAuth client of type **Desktop app**, download its JSON and save it as `client_secret.json` in the secrets folder (`ytauto doctor` shows the path).
6. **Add a channel and sign it in**:
   ```sh
   bin/ytauto channel add daily-facts --niche facts --timezone Asia/Kolkata --slot mon-fri@17:30 --slot sat,sun@10:30
   bin/ytauto channel auth daily-facts --manual
   ```
   On this server use `--manual`: open the printed link on your computer, choose the account **and the channel**
   (Brand Account channels appear in the list), allow access, then paste the address the browser ends up on
   (the page itself won't load, which is expected). The command prints which YouTube channel it signed in to.
7. **Check, try, then schedule**:
   ```sh
   bin/ytauto doctor                 # what is missing
   bin/ytauto make daily-facts       # script + video, no upload: look at data/work/daily-facts/…/video.mp4
   bin/ytauto post daily-facts       # one real upload now
   crontab -e                        # add the line from deploy/crontab.example
   ```

## Commands

| Command | What it does |
|---|---|
| `channel add NAME --niche N [--slot mon-fri@17:30] [--timezone Z] [--format shorts\|long] [--renderer slides\|kidsquiz] [--script claude\|folder]` | new channel config |
| `channel list` / `show NAME` / `auth NAME [--manual \| --start \| --finish ADDRESS]` / `enable NAME` / `disable NAME` | manage channels |
| `script NAME [--topic T]` | print a script only |
| `inbox NAME` | list and check the script files waiting in a `folder` channel's inbox |
| `make NAME [--topic T]` | script + video, keep the files, no upload |
| `post NAME [--topic T]` | make and upload one extra video now |
| `upload NAME FILE --title T [--description D] [--tags a,b] [--privacy P] [--publish-at 2026-12-05T18:00] [--thumbnail F]` | upload a file you made yourself |
| `run-due [NAME…] [--dry-run]` | post every slot that is due (for cron; only one runs at a time) |
| `schedule [NAME…]` / `history NAME` / `quota` / `doctor` | look at things |

## Channel config

`config/channels/<name>.json`. Only what differs from the defaults needs to be there; `channel show` prints the full
merged config. Examples: [config/examples/](config/examples/). Main fields:

| Field | Meaning |
|---|---|
| `niche` | `kids_education`, `tech`, `facts`, `motivation`, `history`, `entertainment` ([ytauto/niches.py](ytauto/niches.py)): sets the prompt style, YouTube category, made-for-kids, colours and tags |
| `renderer` | `slides` (AI script → slides) or `kidsquiz` (kidsQuiz Studio Reel, no AI) |
| `oauth_client` | which `secrets/<name>.json`. Quota is per Google project, so heavy channels can use their own project |
| `upload` | `blocked` (true: never uploads), `privacy`, `category_id`, `made_for_kids`, `playlist_id`, `notify_subscribers` |
| `schedule` | `timezone`, `slots`, `lead_minutes` (upload early as private + `publishAt`), `catch_up_hours`, `max_attempts` |
| `script` | `provider` (`claude`; `folder` for your own scripts, see below; `template` for an offline test), `folder`, `model`, `effort`, `topics`, `extra_instructions`, `target_seconds` |
| `voice` | `engine`: `none`, `espeak`, `gtts` (online Google voice; `voice` = language, `accent` = `co.in` for Indian English), or `command` (e.g. [Piper](https://github.com/rhasspy/piper): `"piper -m voice.onnx -f {out}"`) |
| `video` | `palette`, `font`, `music` (file path), `music_volume`, `watermark` |
| `metadata` | `template` (`generic`/`kidsquiz`), `title_suffix`, `description_footer`, `hashtags`, `extra_tags` |

## How it behaves

- **No double posts.** Each slot (`2026-12-02T17:30` in the channel's timezone) is recorded. A run that finds it done skips it.
- **Failures retry** on later runs, up to `max_attempts`, within `catch_up_hours`. The saved script, video and
  upload session are reused, so a retry costs no extra Claude tokens and resumes a half-finished upload.
  Older slots are recorded as `skipped (missed)`.
- **Quota.** The default is 10,000 units a day per Google project, and an upload costs 1,600 plus 50 for a thumbnail.
  That is about 6 uploads a day **across all channels on that project**. `ytauto` counts usage (`ytauto quota`) and does
  not start an upload that can't finish. A quota stop doesn't use up an attempt. To go further, request a quota increase
  from Google or put channels on separate projects (`oauth_client`). If Google's costs change, set them in
  `config/settings.json` (see `config/settings.example.json`).
- **Shorts**: `format: shorts` renders 1080×1920 and adds `#shorts`. **Made for kids**: the `kids_education` niche
  declares `selfDeclaredMadeForKids: true` (COPPA). Keep that for any channel aimed at children.
- **Claude**: `claude-opus-5-5` at effort `medium`, with JSON-schema output and server-side refusal fallback. The
  prompt asks for well-established facts only. **Still review scripts** (`ytauto make`) before trusting a new channel or
  niche to run unattended.
- **Files**: secrets in `secrets/` (folder 700, tokens 600, git-ignored); state in `data/` (history, quota, logs in
  `data/logs/ytauto.log`, work files deleted after a successful upload).

## Writing your own scripts (`script.provider: folder`)

No AI: each video comes from a text file you write. Put one file per video in `data/inbox/<channel>/` (or the
folder set in `script.folder`). Files are used in name order, so number them: `001-cats.txt`, `002-moon.txt` …

```
Title: Why do cats purr?
Tags: cats, animals, pets
Thumbnail: WHY DO CATS PURR?
Description:
Cats purr when they are happy, but not only then.
---
Why do cats purr?
Cats purr when they are happy... and sometimes when they are hurt.

It helps them heal
Purring vibrates at a frequency that may help bones heal.

Follow for more!
```

- Above `---`: `Title:` (required), `Tags:`, `Thumbnail:`, `Description:` (may run over several lines).
- Below `---`: one slide per block, blocks separated by a blank line. The first line is the text on screen, the
  lines under it are the voiceover; a one-line block uses that line for both. At least 2 slides.
- `.txt`, `.md`, or `.json` in the same shape as AI scripts. Example: [config/examples/inbox-sample.txt](config/examples/inbox-sample.txt),
  channel config: [config/examples/own-scripts.json](config/examples/own-scripts.json).
- When a file is uploaded it moves to `used/`, so it is never posted twice. `make` (preview) leaves it in place.
  A file that can't be read is moved to `rejected/` (and logged) and the next file is used, so one mistake
  doesn't stop the daily posts.
- An empty inbox doesn't fail the slot: `run-due` reports `waiting for scripts` and posts as soon as a file
  appears (within `catch_up_hours`). Run `ytauto inbox NAME` after adding files: it checks each one and says how
  many days they cover. `ytauto doctor` warns when an inbox is empty.

## The kidsQuiz channel

`renderer: kidsquiz` + `metadata.template: kidsquiz` ([config/examples/kidsquiz.json](config/examples/kidsquiz.json))
makes the same Reel and the same title/description as `daily_post.py`. **ytauto must not post to the kidsQuiz
channel:** that example has `"upload": {"blocked": true}` and `"enabled": false`, so `make` works for previews but
`post`, `upload` and `run-due` never upload. Keep both settings if you copy it. **Do not let both post to the same channel**:
either keep the GitHub Actions job (Instagram + YouTube) or switch its `youtube` setting off in admin → Auto-post and let `ytauto` do YouTube.
Topic de-duplication is separate: `ytauto` keeps its own history and does not read Firebase `social/used`.

## Tests

```sh
.venv/bin/python -m unittest discover -s tests -t .
```
Everything external is mocked (YouTube, Google OAuth, Claude, ffmpeg); tests write only to a temp folder.
