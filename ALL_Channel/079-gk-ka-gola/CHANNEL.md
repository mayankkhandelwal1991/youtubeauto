# 79. GK Ka Gola

Roz ek GK quiz.

| | |
|---|---|
| **Channel name** | GK Ka Gola |
| **Handle** | @GKKaGola (checked free on YouTube 2026-12-03; backups: @GKKaGolaHQ, @GKKaGolaTV) |
| **Group** | Study & GK |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Education |
| **Google Cloud project** | `yt-gk-ka-gola` |
| **Posts** | Every day at 7:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `gk-ka-gola` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **GK Ka Gola**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Roz ek GK quiz.

Competitive exams ke liye general knowledge sawaal, jawab ke saath.

Roz naya video, 7:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
gk quiz, general knowledge, gk in hindi, competitive exams, quiz, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #1D4ED8, white, near-black #111827

## 5. Playlists to create

- India GK
- World GK
- Science GK

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-gk-ka-gola`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/gk-ka-gola.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **GK Ka Gola** in the channel list):
   ```sh
   cp ALL_Channel/079-gk-ka-gola/ytauto-channel.json config/channels/gk-ka-gola.json
   bin/ytauto channel auth gk-ka-gola --manual
   ```
3. Try it:
```sh
bin/ytauto script gk-ka-gola        # Claude writes a script: read it
bin/ytauto make gk-ka-gola           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. India ki sabse lambi nadi
2. Rashtriya pratik
3. Sabse bada grah
4. Bharat ke rajya
5. Vitamin ke srot
