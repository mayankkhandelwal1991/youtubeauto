# 90. Purani Kahaniyan

Panchatantra aur lok kathayein.

| | |
|---|---|
| **Channel name** | Purani Kahaniyan |
| **Handle** | @PuraniKahaniyan (checked free on YouTube 2026-12-03; backups: @PuraniKahaniyanHQ, @PuraniKahaniyanTV) |
| **Group** | Stories & kahaniyan |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-purani-kahaniyan` |
| **Posts** | Every day at 5:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `purani-kahaniyan` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Purani Kahaniyan**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Panchatantra aur lok kathayein.

Panchatantra, Jataka aur lok kathaon ki kahaniyan, aaj ke andaaz mein.

Roz naya video, 5:30 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
panchatantra, lok katha, hindi kahani, moral stories, jataka tales, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #9333EA, white, near-black #111827

## 5. Playlists to create

- Panchatantra
- Jataka
- Lok Katha

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-purani-kahaniyan`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/purani-kahaniyan.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Purani Kahaniyan** in the channel list):
   ```sh
   cp ALL_Channel/090-purani-kahaniyan/ytauto-channel.json config/channels/purani-kahaniyan.json
   bin/ytauto channel auth purani-kahaniyan --manual
   ```
3. Try it:
```sh
bin/ytauto script purani-kahaniyan        # Claude writes a script: read it
bin/ytauto make purani-kahaniyan           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Bandar aur magarmachh
2. Baat karne wali gufa
3. Chalak lomdi
4. Neela siyaar
5. Kauwa aur saanp
