# 74. Train Journeys India

India, seen from the train window.

| | |
|---|---|
| **Channel name** | Train Journeys India |
| **Handle** | @TrainJourneysIndia (checked free on YouTube 2026-12-03; backups: @TrainJourneysIndiaHQ, @TrainJourneysIndiaTV) |
| **Group** | Travel |
| **Language** | English |
| **Category** | Travel & Events |
| **Google Cloud project** | `yt-train-journeys-india` |
| **Posts** | Every day at 11:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `train-journeys-india` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Train Journeys India**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
India, seen from the train window.

Famous routes, toy trains and fun facts about Indian Railways.

New Short every day at 11:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
indian railways, train travel, toy train, train facts, rail journey, shorts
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

- Famous Routes
- Toy Trains
- Rail Facts

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Travel & Events**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-train-journeys-india`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/train-journeys-india.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Train Journeys India** in the channel list):
   ```sh
   cp ALL_Channel/074-train-journeys-india/ytauto-channel.json config/channels/train-journeys-india.json
   bin/ytauto channel auth train-journeys-india --manual
   ```
3. Try it:
```sh
bin/ytauto script train-journeys-india        # Claude writes a script: read it
bin/ytauto make train-journeys-india           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The Darjeeling toy train
2. Konkan Railway
3. The Nilgiri Mountain Railway
4. What train coach codes mean
5. How Tatkal works
