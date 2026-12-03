# 78. Desk Battlestation Desi

A great gaming setup without spending big.

| | |
|---|---|
| **Channel name** | Desk Battlestation Desi |
| **Handle** | @DeskBattlestationDesi (checked free on YouTube 2026-12-03; backups: @DeskBattlestationDesiHQ, @DeskBattlestationDesiTV) |
| **Group** | Gaming |
| **Language** | English |
| **Category** | Gaming |
| **Google Cloud project** | `yt-desk-battlestation-desi` |
| **Posts** | Every day at 5:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `desk-battlestation-desi` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Desk Battlestation Desi**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
A great gaming setup without spending big.

Monitors, keyboards, chairs and settings: getting a good setup on a small budget.

New Short every day at 5:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
gaming setup, budget pc, gaming monitor, gaming accessories, tech, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #7C3AED, white, near-black #111827

## 5. Playlists to create

- Monitors
- Accessories
- PC Basics

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Gaming**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-desk-battlestation-desi`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/desk-battlestation-desi.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Desk Battlestation Desi** in the channel list):
   ```sh
   cp ALL_Channel/078-desk-battlestation-desi/ytauto-channel.json config/channels/desk-battlestation-desi.json
   bin/ytauto channel auth desk-battlestation-desi --manual
   ```
3. Try it:
```sh
bin/ytauto script desk-battlestation-desi        # Claude writes a script: read it
bin/ytauto make desk-battlestation-desi           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Refresh rate explained
2. Mechanical vs membrane keyboard
3. Do you need a gaming chair
4. Cable management
5. Upgrading RAM
