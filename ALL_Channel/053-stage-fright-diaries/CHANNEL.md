# 53. Stage Fright Diaries

Stand-up sets from the open mic circuit.

| | |
|---|---|
| **Channel name** | Stage Fright Diaries |
| **Handle** | @StageFrightDiaries (checked free on YouTube 2026-12-03; backups: @StageFrightDiariesHQ, @StageFrightDiariesTV) |
| **Group** | Stand-up & comedy |
| **Language** | English |
| **Category** | Comedy |
| **Google Cloud project** | `yt-stage-fright-diaries` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `stage-fright-diaries` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Stage Fright Diaries**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Stand-up sets from the open mic circuit.

Your own short stand-up clips from open mics, plus what you learned from each set.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
stand up comedy, open mic, comedian, comedy clips, live comedy, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #F59E0B, white, near-black #111827

## 5. Playlists to create

- Sets
- Lessons
- Behind the Mic

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-stage-fright-diaries`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/stage-fright-diaries.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Stage Fright Diaries** in the channel list):
   ```sh
   cp ALL_Channel/053-stage-fright-diaries/ytauto-channel.json config/channels/stage-fright-diaries.json
   bin/ytauto channel auth stage-fright-diaries --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload stage-fright-diaries my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T16:00
```

## 8. Video ideas to film

1. First open mic set
2. Joke that worked
3. Joke that bombed
4. Crowd work moment
5. Preparing a 5-minute set
