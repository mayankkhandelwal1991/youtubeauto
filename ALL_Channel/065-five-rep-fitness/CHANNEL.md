# 65. Five Rep Fitness

Five-minute workouts, no gym needed.

| | |
|---|---|
| **Channel name** | Five Rep Fitness |
| **Handle** | @FiveRepFitness (checked free on YouTube 2026-12-03; backups: @FiveRepFitnessHQ, @FiveRepFitnessTV) |
| **Group** | Health & fitness |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-five-rep-fitness` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `five-rep-fitness` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Five Rep Fitness**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Five-minute workouts, no gym needed.

Short home workouts for busy people. Check with a doctor before starting new exercise.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
home workout, 5 minute workout, fitness, exercise, no equipment, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0891B2, white, near-black #111827

## 5. Playlists to create

- Full Body
- Core
- Stretch

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-five-rep-fitness`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/five-rep-fitness.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Five Rep Fitness** in the channel list):
   ```sh
   cp ALL_Channel/065-five-rep-fitness/ytauto-channel.json config/channels/five-rep-fitness.json
   bin/ytauto channel auth five-rep-fitness --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload five-rep-fitness my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T16:00
```

## 8. Video ideas to film

1. 5-minute full body
2. Desk stretches
3. Beginner core
4. Morning mobility
5. Stair workout
