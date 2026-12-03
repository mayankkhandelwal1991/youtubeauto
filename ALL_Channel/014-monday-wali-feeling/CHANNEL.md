# 14. Monday Wali Feeling

Har working insaan ki relatable baatein.

| | |
|---|---|
| **Channel name** | Monday Wali Feeling |
| **Handle** | @MondayWaliFeeling (checked free on YouTube 2026-12-03; backups: @MondayWaliFeelingHQ, @MondayWaliFeelingTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-monday-wali-feeling` |
| **Posts** | Every day at 11:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `monday-wali-feeling` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Monday Wali Feeling**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Har working insaan ki relatable baatein.

Monday blues se Friday ki khushi tak, har working insaan ki life ke relatable pal.

Roz naya video, 11:30 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
relatable, office memes, monday, weekend, working life, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0EA5E9, white, near-black #111827

## 5. Playlists to create

- Monday Blues
- Friday Feeling
- Commute Life

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-monday-wali-feeling`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/monday-wali-feeling.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Monday Wali Feeling** in the channel list):
   ```sh
   cp ALL_Channel/014-monday-wali-feeling/ytauto-channel.json config/channels/monday-wali-feeling.json
   bin/ytauto channel auth monday-wali-feeling --manual
   ```
3. Try it:
```sh
bin/ytauto script monday-wali-feeling        # Claude writes a script: read it
bin/ytauto make monday-wali-feeling           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Sunday raat ki tension
2. Office jaate waqt traffic
3. Lunch break ka intezaar
4. Friday shaam ka mood
5. Salary aane wala din
