# 21. Pavilion Ki Kahani

Cricket ke itihaas ki kahaniyan.

| | |
|---|---|
| **Channel name** | Pavilion Ki Kahani |
| **Handle** | @PavilionKiKahani (checked free on YouTube 2026-12-03; backups: @PavilionKiKahaniHQ, @PavilionKiKahaniTV) |
| **Group** | Cricket |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Sports |
| **Google Cloud project** | `yt-pavilion-ki-kahani` |
| **Posts** | Every day at 9:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `pavilion-ki-kahani` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Pavilion Ki Kahani**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Cricket ke itihaas ki kahaniyan.

Purane matches, mashhoor khiladi aur yaadgaar pal: cricket ki history, kahani ki tarah.

Roz naya video, 9:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
cricket history, cricket stories, indian cricket, cricket legends, cricket kahani, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #15803D, white, near-black #111827

## 5. Playlists to create

- Legends
- Famous Matches
- India Cricket

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-pavilion-ki-kahani`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/pavilion-ki-kahani.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Pavilion Ki Kahani** in the channel list):
   ```sh
   cp ALL_Channel/021-pavilion-ki-kahani/ytauto-channel.json config/channels/pavilion-ki-kahani.json
   bin/ytauto channel auth pavilion-ki-kahani --manual
   ```
3. Try it:
```sh
bin/ytauto script pavilion-ki-kahani        # Claude writes a script: read it
bin/ytauto make pavilion-ki-kahani           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. 1983 World Cup ki kahani
2. Pehla Test match kab hua
3. Cricket India kaise aaya
4. Pehla ODI match kyun khela gaya
5. T20 cricket ka janam
