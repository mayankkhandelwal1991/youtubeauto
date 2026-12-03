# 69. Neend Nagri

Sleep better, one tip a night.

| | |
|---|---|
| **Channel name** | Neend Nagri |
| **Handle** | @NeendNagri (checked free on YouTube 2026-12-03; backups: @NeendNagriHQ, @NeendNagriTV) |
| **Group** | Health & fitness |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-neend-nagri` |
| **Posts** | Every day at 9:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `neend-nagri` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Neend Nagri**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Sleep better, one tip a night.

The science of sleep and simple habits for better rest.

New Short every day at 9:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
sleep tips, better sleep, insomnia tips, sleep science, rest, shorts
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

- Sleep Science
- Habits
- Bedroom

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-neend-nagri`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/neend-nagri.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Neend Nagri** in the channel list):
   ```sh
   cp ALL_Channel/069-neend-nagri/ytauto-channel.json config/channels/neend-nagri.json
   bin/ytauto channel auth neend-nagri --manual
   ```
3. Try it:
```sh
bin/ytauto script neend-nagri        # Claude writes a script: read it
bin/ytauto make neend-nagri           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Why we dream
2. Same time to bed every day
3. Screens before bed
4. Caffeine and sleep
5. Ideal bedroom temperature
