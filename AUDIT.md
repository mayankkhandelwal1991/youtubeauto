# Audit: kidsQuiz YouTube auto-posting (before the Multi-Channel YouTube Automation build)

Audited: `/var/www/html/mayank/MK/kidsQuiz` (branch `main`, clean, HEAD `19d25f9`). Read-only; nothing was changed.

## 1. What the project is

kidsQuiz is a **kids learning web app + Android wrapper**, not a YouTube tool. It has about 9,500 files and 966 MB.

| Part | Tech |
|---|---|
| Web app (quizzes, stories, 50+ games, Olympiad, multiplayer) | Static HTML/JS, GitHub Pages |
| Android / Android TV app | Kotlin WebView (`android/`) |
| Admin console (`admin/`) | Static HTML/JS + Firebase; `api.php` for Instagram media hosting |
| Automation (`tools/`) | Python 3 scripts run by GitHub Actions |
| Data | `data/quizzes.json`, `games.json`, `stories.json`, `rhymes.json` (local JSON) |
| Backend | **Firebase** Realtime Database + Auth + Cloud Messaging (project `kidsgames-3987c`) |

## 2. Existing YouTube auto-posting: how it runs today

All of it lives in **one file, `tools/social/daily_post.py` (413 lines)**, plus its settings page `admin/social.html`.

```
GitHub Actions cron (.github/workflows/social-daily.yml)
  Mon–Fri 12:00 UTC, Sat–Sun 05:00 UTC
  └─ daily_post.py
      1. Firebase RTDB: read social/settings (enabled, platforms, cats, levels, music, playlist)
      2. Pick the slot: social/log/<day>, or <day>-2… for --force extra posts
      3. Pick the topic: rotate through cats × levels by day number; skip social/used questions
      4. make_video():
           serve the repo on 127.0.0.1:8765 → headless Chrome over DevTools
           → open admin/index.html → call window.KQAuto(opts)
           → canvas + MediaRecorder record the Reel in the browser (≈40 s)
           → copy the blob out in 2 MB base64 pieces; copy __coverJpeg out as the thumbnail
           → ffmpeg: H.264/AAC, 30 fps, faststart
      5. Firebase: read socialSecret (igToken, ytClientId, ytClientSecret, ytRefresh)
      6. post_instagram(): Reels resumable upload, polls status, publishes, refreshes the token weekly
      7. post_youtube(): refresh token → access token → resumable videos.insert
           → thumbnails.set → playlistItems.insert (optional)
      8. Firebase: write social/log/<slot>, social/used/<hash>, promo/posts/<code>
```

### Reusable parts (good quality, keep)

| Function | Lines | Reuse |
|---|---|---|
| `post_youtube()` | 276–305 | **Core of the new publisher.** Resumable upload, thumbnail, playlist. Plain `requests`, no SDK. |
| `yt_token()` | 266–273 | Refresh-token → access-token exchange. Works for any channel if given that channel's credentials. |
| `yt_err()` | 308–313 | Error formatting |
| `yt_meta()` | 316–345 | Title/description/tag generator, **kids-quiz specific**. Becomes the "kids education" template. |
| `make_video()` + `Chrome` | 80–193 | Video generator for the kids niche (browser-rendered). Keep as one "renderer" plugin. |
| `post_instagram()` | 197–262 | Not in scope, but keep it working |
| Slot / dedupe logic | 357–381 | Idea reusable; storage must move to local JSON |

### Hard-coded limits that block multi-channel use

| Problem | Where |
|---|---|
| One channel only: a single `ytRefresh` in `socialSecret` | `yt_token`, `social.html:251` |
| Upload options fixed: `public`, `categoryId 27`, `madeForKids=True`, language `en` | `post_youtube:278-280` |
| No scheduled publish (`publishAt`) | `post_youtube` |
| Video upload is one `PUT` of the whole file with no resume/retry on 5xx or network failure | `:287-290` |
| No quota tracking (an upload costs 1,600 units; the default quota is 10,000 a day, about 6 uploads) | — |
| No local logging: output goes to stdout only | `log()` |
| Every state read/write goes through Firebase; it fails without `FIREBASE_SA_JSON` (except `--dry-run`) | `DB` class |
| Scheduling exists only as GitHub Actions cron | workflow |
| OAuth connect is a browser popup on GitHub Pages (Web client + JS origin); there is no local/desktop flow | `social.html:233-256` |
| No AI script generation. Content comes from the static `data/quizzes.json` bank. | — |

### Not present at all
- Multi-channel or multi-account management
- AI script generation (no OpenAI/Claude/Gemini calls anywhere)
- Text-to-speech or voiceover (`voice: False` is hard-coded)
- Niches other than the kids quiz
- A local scheduler
- Upload history per channel (only `social/log/<day>` for the one channel)

## 3. Firebase: actual usage

Firebase is **essential to the kids app itself** and must stay for it:

| Firebase use | Used by | Needed by the YouTube system? |
|---|---|---|
| Auth (Google sign-in) | app, admin gate, leaderboards, Android | No |
| RTDB `leaderboards`, `attempts`, `sessions`, `playtime`, `wallets`, `classes`, `lobby`, `tasks` | app, games, multiplayer | No |
| RTDB `growth`, `stats`, `push`, `pushlog`, `config`, `admin` | admin console, Play stats job | No |
| Cloud Messaging | Android push | No |
| **RTDB `social/settings`, `social/meta`, `social/log`, `social/used`** | auto-post job + `admin/social.html` | **Yes: the only coupling** |
| **RTDB `socialSecret`** (IG + YT tokens) | auto-post job (write-only from admin) | **Yes** |
| RTDB `promo/posts` | job writes; Studio History reads (click tracking) | Optional |

**Conclusion:** only the `social/*`, `socialSecret` and `promo/posts` paths touch YouTube posting. These can move to local JSON safely. **Removing Firebase from kidsQuiz as a whole would break the app; that is not proposed.** The plan is a compatibility mode: the new tool uses local JSON by default, and an optional `--firebase` backend keeps the current GitHub Actions job and the admin page working unchanged.

## 4. Security findings (action needed)

1. **🔴 GitHub personal access token in the git remote URL.** `git remote -v` in kidsQuiz shows `https://<user>:ghp_…@github.com/…`. Anyone who can read this machine's `.git/config` or shell history has push access. **Revoke it in GitHub → Settings → Developer settings → Tokens**, then `git remote set-url origin https://github.com/mayankkhandelwal1991/kidsQuiz.git` and use `gh auth login` or a credential helper.
2. 🟡 `PlayStoreThings/` holds a Firebase admin-SDK key and an OAuth `client_secret_*.json`. Both are gitignored and were never committed (checked `git log --all`), but they sit inside a web-served directory (`/var/www/html`). Move them to `~/keystores/kidsquiz/` like the signing key.
3. 🟢 `google-services.json` is committed. That is normal (it holds public identifiers).

## 5. Local environment check

| Need | Status |
|---|---|
| Python | 3.8.10. End-of-life; the Google client libraries need ≥3.9. **Recommend 3.11+ in a venv.** |
| `requests`, `websocket-client` | installed |
| `google-auth` / `google-auth-oauthlib` | **missing** |
| Google Chrome | installed (`/usr/bin/google-chrome`) |
| ffmpeg | **missing**. Required for the H.264 conversion and for any new video renderer. `sudo apt install ffmpeg` |

## 6. Proposed architecture (to confirm)

New Python package in `YouTubeAuto/`. kidsQuiz stays a content source and is not modified.

```
YouTubeAuto/
  ytauto/
    channels.py      channel registry + per-channel OAuth (installed-app flow, local token files)
    publisher.py     ← post_youtube/yt_token/yt_err from daily_post.py, generalised:
                       any channel, visibility, publishAt, category, madeForKids, language,
                       chunked resumable upload with retry, thumbnail, playlist, quota log
    store.py         JSON store (atomic writes): history, used-content, queue; optional Firebase backend
    scheduler.py     local scheduler: per-channel cron-like slots, run from cron/systemd timer
    scripts/         AI script generation per niche (kids-edu, tech, facts, motivation, history, entertainment)
    renderers/
      kidsquiz.py    ← make_video()/Chrome from daily_post.py (unchanged behaviour)
      generic.py     new: script → TTS + images/slides → ffmpeg
    metadata/        ← yt_meta() as the kids template, plus per-niche templates
  config/channels/<name>.json     settings, niche, schedule, template (no secrets)
  secrets/<name>.token.json       per-channel OAuth tokens (gitignored, chmod 600)
  data/history/<name>.json        per-channel upload history
  cli.py             ytauto channel add|list|auth · generate · upload · schedule · run-due
```

`daily_post.py` keeps working as it is. Once the new publisher is proven, it can import `ytauto.publisher` in place of its own copy: one implementation, no duplicate.
