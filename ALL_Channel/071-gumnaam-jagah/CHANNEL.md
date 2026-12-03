# 71. Gumnaam Jagah

Lesser-known places worth a visit.

| | |
|---|---|
| **Channel name** | Gumnaam Jagah |
| **Handle** | @GumnaamJagah (checked free on YouTube 2026-12-03; backups: @GumnaamJagahHQ, @GumnaamJagahTV) |
| **Group** | Travel |
| **Language** | English |
| **Category** | Travel & Events |
| **Google Cloud project** | `yt-gumnaam-jagah` |
| **Posts** | Every day at 7:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `gumnaam-jagah` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Gumnaam Jagah**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Lesser-known places worth a visit.

Beautiful places in India that most tourists miss, with how and when to visit.

New Short every day at 7:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
offbeat travel, hidden places, india travel, travel guide, hill stations, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0284C7, white, near-black #111827

## 5. Playlists to create

- Mountains
- Beaches
- Villages

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Travel & Events**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-gumnaam-jagah`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/gumnaam-jagah.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Gumnaam Jagah** in the channel list):
   ```sh
   cp ALL_Channel/071-gumnaam-jagah/ytauto-channel.json config/channels/gumnaam-jagah.json
   bin/ytauto channel auth gumnaam-jagah --manual
   ```
3. Try it:
```sh
bin/ytauto script gumnaam-jagah        # Claude writes a script: read it
bin/ytauto make gumnaam-jagah           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Ziro Valley
2. Gokarna
3. Chopta
4. Majuli island
5. Gandikota
