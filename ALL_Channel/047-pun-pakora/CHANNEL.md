# 47. Pun Pakora

One terrible pun a day.

| | |
|---|---|
| **Channel name** | Pun Pakora |
| **Handle** | @PunPakora (checked free on YouTube 2026-12-03; backups: @PunPakoraHQ, @PunPakoraTV) |
| **Group** | Stand-up & comedy |
| **Language** | English |
| **Category** | Comedy |
| **Google Cloud project** | `yt-pun-pakora` |
| **Posts** | Every day at 7:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `pun-pakora` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Pun Pakora**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One terrible pun a day.

Groan-worthy, family-friendly puns and dad jokes, served daily.

New Short every day at 7:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
puns, dad jokes, funny, clean jokes, wordplay, shorts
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

- Food Puns
- Animal Puns
- Science Puns

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-pun-pakora`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/pun-pakora.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Pun Pakora** in the channel list):
   ```sh
   cp ALL_Channel/047-pun-pakora/ytauto-channel.json config/channels/pun-pakora.json
   bin/ytauto channel auth pun-pakora --manual
   ```
3. Try it:
```sh
bin/ytauto script pun-pakora        # Claude writes a script: read it
bin/ytauto make pun-pakora           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Food puns
2. Animal puns
3. Science puns
4. Job puns
5. Weather puns
