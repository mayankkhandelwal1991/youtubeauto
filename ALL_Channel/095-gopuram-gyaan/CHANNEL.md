# 95. Gopuram Gyaan

India's great temples and their history.

| | |
|---|---|
| **Channel name** | Gopuram Gyaan |
| **Handle** | @GopuramGyaan (checked free on YouTube 2026-12-03; backups: @GopuramGyaanHQ, @GopuramGyaanTV) |
| **Group** | Culture & festivals |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-gopuram-gyaan` |
| **Posts** | Every day at 7:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `gopuram-gyaan` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Gopuram Gyaan**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
India's great temples and their history.

Architecture, history and traditions of famous temples across India.

New Short every day at 7:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
indian temples, temple architecture, temples of india, heritage, history, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #C2410C, white, near-black #111827

## 5. Playlists to create

- South India
- North India
- Architecture

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-gopuram-gyaan`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/gopuram-gyaan.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Gopuram Gyaan** in the channel list):
   ```sh
   cp ALL_Channel/095-gopuram-gyaan/ytauto-channel.json config/channels/gopuram-gyaan.json
   bin/ytauto channel auth gopuram-gyaan --manual
   ```
3. Try it:
```sh
bin/ytauto script gopuram-gyaan        # Claude writes a script: read it
bin/ytauto make gopuram-gyaan           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Brihadeeswarar temple
2. Konark Sun Temple
3. Khajuraho
4. Temple architecture styles
5. Meenakshi temple
