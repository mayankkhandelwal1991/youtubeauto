# 76. Joypad Jalebi

One gaming fact every day.

| | |
|---|---|
| **Channel name** | Joypad Jalebi |
| **Handle** | @JoypadJalebi (checked free on YouTube 2026-12-03; backups: @JoypadJalebiHQ, @JoypadJalebiTV) |
| **Group** | Gaming |
| **Language** | English |
| **Category** | Gaming |
| **Google Cloud project** | `yt-joypad-jalebi` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `joypad-jalebi` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Joypad Jalebi**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One gaming fact every day.

The history, records and surprising facts of video games.

New Short every day at 2:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
gaming facts, video games, gaming history, gamer, game trivia, shorts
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

- History
- Records
- Consoles

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Gaming**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-joypad-jalebi`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/joypad-jalebi.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Joypad Jalebi** in the channel list):
   ```sh
   cp ALL_Channel/076-joypad-jalebi/ytauto-channel.json config/channels/joypad-jalebi.json
   bin/ytauto channel auth joypad-jalebi --manual
   ```
3. Try it:
```sh
bin/ytauto script joypad-jalebi        # Claude writes a script: read it
bin/ytauto make joypad-jalebi           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The first video game
2. Why consoles have generations
3. What frame rate means
4. The first home console
5. How game save files work
