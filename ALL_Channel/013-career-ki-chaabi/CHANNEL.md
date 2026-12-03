# 13. Career Ki Chaabi

Naukri mein aage badhne ke seedhe tips.

| | |
|---|---|
| **Channel name** | Career Ki Chaabi |
| **Handle** | @CareerKiChaabi (checked free on YouTube 2026-12-03; backups: @CareerKiChaabiHQ, @CareerKiChaabiTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-career-ki-chaabi` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `career-ki-chaabi` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Career Ki Chaabi**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Naukri mein aage badhne ke seedhe tips.

Career growth, communication, email likhna, meeting mein bolna: corporate life ki zaroori skills, aasaan bhasha mein.

Roz naya video, 10:00 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
career tips, corporate tips, office skills, career growth, professional skills, hindi, hinglish, shorts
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

- Communication
- Career Growth
- Email Tips

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-career-ki-chaabi`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/career-ki-chaabi.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Career Ki Chaabi** in the channel list):
   ```sh
   cp ALL_Channel/013-career-ki-chaabi/ytauto-channel.json config/channels/career-ki-chaabi.json
   bin/ytauto channel auth career-ki-chaabi --manual
   ```
3. Try it:
```sh
bin/ytauto script career-ki-chaabi        # Claude writes a script: read it
bin/ytauto make career-ki-chaabi           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Professional email kaise likhein
2. Meeting mein confidently kaise bolein
3. Promotion ke liye 3 aadatein
4. Boss se feedback kaise maangein
5. Time management ka 2-minute rule
