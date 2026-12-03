# 40. Classical Dance Stories

The stories behind India's classical dances.

| | |
|---|---|
| **Channel name** | Classical Dance Stories |
| **Handle** | @ClassicalDanceStories (checked free on YouTube 2026-12-03; backups: @ClassicalDanceStoriesHQ, @ClassicalDanceStoriesTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-classical-dance-stories` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `classical-dance-stories` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Classical Dance Stories**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The stories behind India's classical dances.

Bharatanatyam, Kathak, Odissi, Kuchipudi and more: their history, costumes and meaning.

New Short every day at 2:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
indian classical dance, bharatanatyam, kathak, odissi, kuchipudi, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #DB2777, white, near-black #111827

## 5. Playlists to create

- Dance Forms
- Mudras
- History

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-classical-dance-stories`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/classical-dance-stories.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Classical Dance Stories** in the channel list):
   ```sh
   cp ALL_Channel/040-classical-dance-stories/ytauto-channel.json config/channels/classical-dance-stories.json
   bin/ytauto channel auth classical-dance-stories --manual
   ```
3. Try it:
```sh
bin/ytauto script classical-dance-stories        # Claude writes a script: read it
bin/ytauto make classical-dance-stories           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Bharatanatyam in one minute
2. What Kathak means
3. Odissi and the temples of Odisha
4. What a mudra is
5. How many classical dances India recognises
