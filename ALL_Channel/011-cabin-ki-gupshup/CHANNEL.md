# 11. Cabin Ki Gupshup

Office life ki baatein, chai ke saath.

| | |
|---|---|
| **Channel name** | Cabin Ki Gupshup |
| **Handle** | @CabinKiGupshup (checked free on YouTube 2026-12-03; backups: @CabinKiGupshupHQ, @CabinKiGupshupTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-cabin-ki-gupshup` |
| **Posts** | Every day at 7:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `cabin-ki-gupshup` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cabin Ki Gupshup**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Office life ki baatein, chai ke saath.

Office ki daily situations, boss, meetings, deadlines aur dosti: sab kuch halke-phulke andaaz mein.

Roz naya video, 7:00 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
office comedy, office life, corporate life, office jokes, naukri, hindi, hinglish, shorts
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

- Boss Moments
- Meeting Madness
- Chai Break

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cabin-ki-gupshup`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cabin-ki-gupshup.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cabin Ki Gupshup** in the channel list):
   ```sh
   cp ALL_Channel/011-cabin-ki-gupshup/ytauto-channel.json config/channels/cabin-ki-gupshup.json
   bin/ytauto channel auth cabin-ki-gupshup --manual
   ```
3. Try it:
```sh
bin/ytauto script cabin-ki-gupshup        # Claude writes a script: read it
bin/ytauto make cabin-ki-gupshup           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Jab boss bole "quick call"
2. Monday morning ki meeting
3. Deadline kal hai, kaam aaj shuru
4. Office ka wo dost jo sab jaanta hai
5. Leave maangne ke 5 tareeke
