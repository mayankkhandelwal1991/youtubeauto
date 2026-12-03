# 2. Cosmo Kettle

Space, planets and the universe, explained in 60 seconds.

| | |
|---|---|
| **Channel name** | Cosmo Kettle |
| **Handle** | @CosmoKettle (checked free on YouTube 2026-12-03; backups: @CosmoKettleHQ, @CosmoKettleTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Science & Technology |
| **Google Cloud project** | `yt-cosmo-kettle` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `cosmo-kettle` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cosmo Kettle**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Space is huge, strange and beautiful. We explain it one minute at a time.

Planets, stars, black holes, the Moon, rockets and the big questions about our universe, explained simply with real science.

New Short every day at 10:00 AM (IST).
Subscribe and look up with us.

Which space question should we answer next? Ask in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
space, universe, astronomy, planets, solar system, black hole, nasa, space facts, cosmos, shorts, science
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Black #0B0C10, purple #6C3CE1, orange #FF8C42

## 5. Playlists to create

- Planets
- Stars & Black Holes
- The Moon
- Space Questions

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Science & Technology**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cosmo-kettle`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cosmo-kettle.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cosmo Kettle** in the channel list):
   ```sh
   cp ALL_Channel/002-cosmo-kettle/ytauto-channel.json config/channels/cosmo-kettle.json
   bin/ytauto channel auth cosmo-kettle --manual
   ```
3. Try it:
```sh
bin/ytauto inbox cosmo-kettle        # checks the scripts in scripts/
bin/ytauto make cosmo-kettle           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
