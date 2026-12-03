# 72. Ajooba Minute

The wonders of the world, one minute each.

| | |
|---|---|
| **Channel name** | Ajooba Minute |
| **Handle** | @AjoobaMinute (checked free on YouTube 2026-12-03; backups: @AjoobaMinuteHQ, @AjoobaMinuteTV) |
| **Group** | Travel |
| **Language** | English |
| **Category** | Travel & Events |
| **Google Cloud project** | `yt-ajooba-minute` |
| **Posts** | Every day at 8:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `ajooba-minute` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Ajooba Minute**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The wonders of the world, one minute each.

The ancient and modern wonders of the world, their history and secrets.

New Short every day at 8:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
wonders of the world, world travel, taj mahal, machu picchu, history, shorts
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

- Ancient Wonders
- Modern Wonders
- Secrets

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Travel & Events**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-ajooba-minute`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/ajooba-minute.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Ajooba Minute** in the channel list):
   ```sh
   cp ALL_Channel/072-ajooba-minute/ytauto-channel.json config/channels/ajooba-minute.json
   bin/ytauto channel auth ajooba-minute --manual
   ```
3. Try it:
```sh
bin/ytauto script ajooba-minute        # Claude writes a script: read it
bin/ytauto make ajooba-minute           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The Taj Mahal
2. Machu Picchu
3. Petra
4. Chichen Itza
5. The Colosseum
