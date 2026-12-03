# 17. Appraisal Season

Hike, rating aur umeedein.

| | |
|---|---|
| **Channel name** | Appraisal Season |
| **Handle** | @AppraisalSeason (checked free on YouTube 2026-12-03; backups: @AppraisalSeasonHQ, @AppraisalSeasonTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-appraisal-season` |
| **Posts** | Every day at 4:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `appraisal-season` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Appraisal Season**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Hike, rating aur umeedein.

Appraisal, increment aur performance review ki duniya, mazedaar andaaz mein.

Roz naya video, 4:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
appraisal, salary hike, performance review, office comedy, increment, hindi, hinglish, shorts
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

- Ratings
- Hike Hopes
- Review Meeting

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-appraisal-season`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/appraisal-season.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Appraisal Season** in the channel list):
   ```sh
   cp ALL_Channel/017-appraisal-season/ytauto-channel.json config/channels/appraisal-season.json
   bin/ytauto channel auth appraisal-season --manual
   ```
3. Try it:
```sh
bin/ytauto script appraisal-season        # Claude writes a script: read it
bin/ytauto make appraisal-season           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Self-review mein kya likhein
2. Rating 3 ka matlab
3. Hike letter khulne se pehle
4. Manager ka "next year pakka"
5. Appraisal ke baad resume update
