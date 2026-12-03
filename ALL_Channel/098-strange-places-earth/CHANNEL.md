# 98. Strange Places Earth

The strangest places on our planet.

| | |
|---|---|
| **Channel name** | Strange Places Earth |
| **Handle** | @StrangePlacesEarth (checked free on YouTube 2026-12-03; backups: @StrangePlacesEarthHQ, @StrangePlacesEarthTV) |
| **Group** | Mysteries & myths |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-strange-places-earth` |
| **Posts** | Every day at 11:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `strange-places-earth` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Strange Places Earth**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The strangest places on our planet.

Pink lakes, glowing beaches and places that look like another world.

New Short every day at 11:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
strange places, weird places, amazing places, nature, travel, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #334155, white, near-black #111827

## 5. Playlists to create

- Lakes
- Deserts
- Caves

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-strange-places-earth`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/strange-places-earth.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Strange Places Earth** in the channel list):
   ```sh
   cp ALL_Channel/098-strange-places-earth/ytauto-channel.json config/channels/strange-places-earth.json
   bin/ytauto channel auth strange-places-earth --manual
   ```
3. Try it:
```sh
bin/ytauto script strange-places-earth        # Claude writes a script: read it
bin/ytauto make strange-places-earth           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Lake Hillier's pink water
2. Glowing bioluminescent beaches
3. Salar de Uyuni
4. Door to Hell crater
5. Socotra island
