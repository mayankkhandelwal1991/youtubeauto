# 9. Sochne Wali Science

How your brain works, and how to use it better.

| | |
|---|---|
| **Channel name** | Sochne Wali Science |
| **Handle** | @SochneWaliScience (checked free on YouTube 2026-12-03; backups: @SochneWaliScienceHQ, @SochneWaliScienceTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-sochne-wali-science` |
| **Posts** | Every day at 8:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `sochne-wali-science` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Sochne Wali Science**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
How your mind really works, backed by research.

Memory, learning, attention and habits: one idea from psychology every day, with simple ways to use it in study, work and life.

New Short every day at 8:00 PM (IST).
Subscribe and understand your mind a little better every day.

This channel is for learning, not medical advice.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
psychology, psychology facts, brain, memory, study tips, learning, mind, how to study, human behaviour, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Indigo #312E81, pink #EC4899, white

## 5. Playlists to create

- Memory & Study
- Habits
- How We Think

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-sochne-wali-science`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/sochne-wali-science.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Sochne Wali Science** in the channel list):
   ```sh
   cp ALL_Channel/009-sochne-wali-science/ytauto-channel.json config/channels/sochne-wali-science.json
   bin/ytauto channel auth sochne-wali-science --manual
   ```
3. Try it:
```sh
bin/ytauto inbox sochne-wali-science        # checks the scripts in scripts/
bin/ytauto make sochne-wali-science           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
