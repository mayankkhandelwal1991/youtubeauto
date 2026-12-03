# 82. Why Wala Science

Science questions, answered simply.

| | |
|---|---|
| **Channel name** | Why Wala Science |
| **Handle** | @WhyWalaScience (checked free on YouTube 2026-12-03; backups: @WhyWalaScienceHQ, @WhyWalaScienceTV) |
| **Group** | Study & GK |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-why-wala-science` |
| **Posts** | Every day at 10:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `why-wala-science` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Why Wala Science**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Science questions, answered simply.

Why is the sky blue? Why do we have seasons? Everyday science, explained.

New Short every day at 10:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
science, science explained, physics, chemistry, biology, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #1D4ED8, white, near-black #111827

## 5. Playlists to create

- Physics
- Chemistry
- Biology

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-why-wala-science`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/why-wala-science.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Why Wala Science** in the channel list):
   ```sh
   cp ALL_Channel/082-why-wala-science/ytauto-channel.json config/channels/why-wala-science.json
   bin/ytauto channel auth why-wala-science --manual
   ```
3. Try it:
```sh
bin/ytauto script why-wala-science        # Claude writes a script: read it
bin/ytauto make why-wala-science           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Why the sky is blue
2. Why we have seasons
3. How rainbows form
4. Why ice floats
5. How plants make food
