# 84. Naksha Nugget

The world's geography in 60 seconds.

| | |
|---|---|
| **Channel name** | Naksha Nugget |
| **Handle** | @NakshaNugget (checked free on YouTube 2026-12-03; backups: @NakshaNuggetHQ, @NakshaNuggetTV) |
| **Group** | Study & GK |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-naksha-nugget` |
| **Posts** | Every day at 8:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `naksha-nugget` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Naksha Nugget**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The world's geography in 60 seconds.

Rivers, mountains, deserts and countries: geography facts for students and curious minds.

New Short every day at 8:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
geography, world geography, india geography, maps, gk, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #1D4ED8, white, near-black #111827

## 5. Playlists to create

- India
- World
- Physical Geography

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-naksha-nugget`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/naksha-nugget.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Naksha Nugget** in the channel list):
   ```sh
   cp ALL_Channel/084-naksha-nugget/ytauto-channel.json config/channels/naksha-nugget.json
   bin/ytauto channel auth naksha-nugget --manual
   ```
3. Try it:
```sh
bin/ytauto script naksha-nugget        # Claude writes a script: read it
bin/ytauto make naksha-nugget           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Why deserts form
2. The longest rivers
3. How mountains form
4. Time zones explained
5. Latitude and longitude
