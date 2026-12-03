# 12. Boss Vs Banda

Boss aur employee ki roz ki takkar.

| | |
|---|---|
| **Channel name** | Boss Vs Banda |
| **Handle** | @BossVsBanda (checked free on YouTube 2026-12-03; backups: @BossVsBandaHQ, @BossVsBandaTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-boss-vs-banda` |
| **Posts** | Every day at 8:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `boss-vs-banda` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Boss Vs Banda**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Boss aur employee ki roz ki takkar.

Har office mein ek boss aur ek banda hota hai. Hum dikhate hain dono ki side, comedy ke saath.

Roz naya video, 8:30 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
boss comedy, office comedy, employee life, office humour, corporate comedy, hindi, hinglish, shorts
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

- Boss Says
- Employee Replies
- Appraisal Season

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-boss-vs-banda`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/boss-vs-banda.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Boss Vs Banda** in the channel list):
   ```sh
   cp ALL_Channel/012-boss-vs-banda/ytauto-channel.json config/channels/boss-vs-banda.json
   bin/ytauto channel auth boss-vs-banda --manual
   ```
3. Try it:
```sh
bin/ytauto script boss-vs-banda        # Claude writes a script: read it
bin/ytauto make boss-vs-banda           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Boss ka "5 minute ka kaam"
2. Weekend pe office ka message
3. Appraisal se pehle vs baad
4. Work from home mein camera on
5. Naya intern pehle din
