# 92. Umeed Ki Potli

Himmat dene wali kahaniyan.

| | |
|---|---|
| **Channel name** | Umeed Ki Potli |
| **Handle** | @UmeedKiPotli (checked free on YouTube 2026-12-03; backups: @UmeedKiPotliHQ, @UmeedKiPotliTV) |
| **Group** | Stories & kahaniyan |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-umeed-ki-potli` |
| **Posts** | Every day at 8:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `umeed-ki-potli` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Umeed Ki Potli**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Himmat dene wali kahaniyan.

Mehnat, himmat aur umeed ki chhoti kahaniyan jo din bana dein.

Roz naya video, 8:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
motivational stories, prerna, hindi motivation, inspiring stories, kahani, hindi, hinglish, shorts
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

- Mehnat
- Himmat
- Umeed

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-umeed-ki-potli`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/umeed-ki-potli.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Umeed Ki Potli** in the channel list):
   ```sh
   cp ALL_Channel/092-umeed-ki-potli/ytauto-channel.json config/channels/umeed-ki-potli.json
   bin/ytauto channel auth umeed-ki-potli --manual
   ```
3. Try it:
```sh
bin/ytauto script umeed-ki-potli        # Claude writes a script: read it
bin/ytauto make umeed-ki-potli           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Hathi aur rassi
2. Do mendhak
3. Patthar todne wala
4. Baaz ki udaan
5. Kumhaar aur mitti
