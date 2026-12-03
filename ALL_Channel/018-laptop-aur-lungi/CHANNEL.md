# 18. Laptop Aur Lungi

Ghar se kaam, ghar wale saath.

| | |
|---|---|
| **Channel name** | Laptop Aur Lungi |
| **Handle** | @LaptopAurLungi (checked free on YouTube 2026-12-03; backups: @LaptopAurLungiHQ, @LaptopAurLungiTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-laptop-aur-lungi` |
| **Posts** | Every day at 5:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `laptop-aur-lungi` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Laptop Aur Lungi**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Ghar se kaam, ghar wale saath.

Work from home ki asli kahani: mute button, doorbell, aur ghar walon ke sawaal.

Roz naya video, 5:30 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
work from home, wfh, wfh life, online meeting, office comedy, hindi, hinglish, shorts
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

- Meeting Mishaps
- Ghar Wale
- WFH Tips

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-laptop-aur-lungi`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/laptop-aur-lungi.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Laptop Aur Lungi** in the channel list):
   ```sh
   cp ALL_Channel/018-laptop-aur-lungi/ytauto-channel.json config/channels/laptop-aur-lungi.json
   bin/ytauto channel auth laptop-aur-lungi --manual
   ```
3. Try it:
```sh
bin/ytauto script laptop-aur-lungi        # Claude writes a script: read it
bin/ytauto make laptop-aur-lungi           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Mute bhool gaye
2. Meeting ke beech doorbell
3. Mummy ka sawaal "kaam kya karte ho"
4. WFH desk setup tips
5. Laptop band karne ka sahi time
