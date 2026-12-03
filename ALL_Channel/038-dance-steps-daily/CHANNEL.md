# 38. Dance Steps Daily

Learn one dance step every day.

| | |
|---|---|
| **Channel name** | Dance Steps Daily |
| **Handle** | @DanceStepsDaily (checked free on YouTube 2026-12-03; backups: @DanceStepsDailyHQ, @DanceStepsDailyTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-dance-steps-daily` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `dance-steps-daily` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Dance Steps Daily**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Learn one dance step every day.

Short, easy step-by-step dance tutorials for beginners. Film yourself and follow along.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
dance tutorial, learn to dance, dance steps, beginner dance, easy dance, shorts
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

- Beginner Steps
- Footwork
- Combos

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-dance-steps-daily`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/dance-steps-daily.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Dance Steps Daily** in the channel list):
   ```sh
   cp ALL_Channel/038-dance-steps-daily/ytauto-channel.json config/channels/dance-steps-daily.json
   bin/ytauto channel auth dance-steps-daily --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload dance-steps-daily my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T11:30
```

## 8. Video ideas to film

1. Basic step-touch
2. The grapevine
3. Body roll basics
4. Simple 8-count combo
5. How to count music for dance
