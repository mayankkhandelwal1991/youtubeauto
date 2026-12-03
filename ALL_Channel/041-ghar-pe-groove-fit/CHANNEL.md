# 41. Ghar Pe Groove Fit

Dance your way fit at home.

| | |
|---|---|
| **Channel name** | Ghar Pe Groove Fit |
| **Handle** | @GharPeGrooveFit (checked free on YouTube 2026-12-03; backups: @GharPeGrooveFitHQ, @GharPeGrooveFitTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-ghar-pe-groove-fit` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `ghar-pe-groove-fit` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Ghar Pe Groove Fit**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Dance your way fit at home.

Short dance workouts you can do in your living room. Fun first, fitness follows.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
dance workout, dance fitness, home workout, zumba style, cardio dance, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #DB2777, white, near-black #111827

## 5. Playlists to create

- 5-Minute Workouts
- Warm Up
- Cool Down

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-ghar-pe-groove-fit`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/ghar-pe-groove-fit.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Ghar Pe Groove Fit** in the channel list):
   ```sh
   cp ALL_Channel/041-ghar-pe-groove-fit/ytauto-channel.json config/channels/ghar-pe-groove-fit.json
   bin/ytauto channel auth ghar-pe-groove-fit --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload ghar-pe-groove-fit my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T16:00
```

## 8. Video ideas to film

1. 5-minute dance warm-up
2. Low-impact dance cardio
3. Dance workout for beginners
4. Cool-down stretch
5. Dance break at work
