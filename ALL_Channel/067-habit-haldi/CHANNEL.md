# 67. Habit Haldi

Small habits for a healthier life.

| | |
|---|---|
| **Channel name** | Habit Haldi |
| **Handle** | @HabitHaldi (checked free on YouTube 2026-12-03; backups: @HabitHaldiHQ, @HabitHaldiTV) |
| **Group** | Health & fitness |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-habit-haldi` |
| **Posts** | Every day at 7:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `habit-haldi` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Habit Haldi**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Small habits for a healthier life.

Sleep, water, walking and simple daily habits, backed by well-established health advice. Not medical advice.

New Short every day at 7:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
healthy habits, health tips, wellness, lifestyle, self care, shorts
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

- Sleep
- Movement
- Daily Habits

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-habit-haldi`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/habit-haldi.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Habit Haldi** in the channel list):
   ```sh
   cp ALL_Channel/067-habit-haldi/ytauto-channel.json config/channels/habit-haldi.json
   bin/ytauto channel auth habit-haldi --manual
   ```
3. Try it:
```sh
bin/ytauto script habit-haldi        # Claude writes a script: read it
bin/ytauto make habit-haldi           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Why walking after meals helps
2. Drink water through the day
3. Screen breaks for your eyes
4. Stretch every hour
5. Morning sunlight
