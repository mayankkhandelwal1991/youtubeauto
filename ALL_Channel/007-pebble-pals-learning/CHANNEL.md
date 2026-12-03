# 7. Pebble Pals Learning

Colours, shapes, numbers and letters for little ones.

| | |
|---|---|
| **Channel name** | Pebble Pals Learning |
| **Handle** | @PebblePalsLearning (checked free on YouTube 2026-12-03; backups: @PebblePalsLearningHQ, @PebblePalsLearningTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-pebble-pals-learning` |
| **Posts** | Every day at 5:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `pebble-pals-learning` |

> **Made for kids.** In YouTube Studio → Settings → Channel → Advanced settings, choose "Yes, set this channel as made for kids". YouTube turns off comments and personalised ads on kids content (COPPA).

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Pebble Pals Learning**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Happy, simple learning for little ones.

Colours, shapes, numbers, letters and animals in short, bright videos for young children to watch with a grown-up.

New video every day at 5:00 PM (IST).
Made for kids.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
kids learning, preschool, toddler learning, colours for kids, shapes for kids, numbers, abc, learning for kids, kindergarten, nursery
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Sky blue #7DD3FC, sunny yellow #FDE047, red #F87171, green #4ADE80

## 5. Playlists to create

- Colours
- Shapes
- Numbers
- Letters

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**, audience **Made for kids**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-pebble-pals-learning`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/pebble-pals-learning.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Pebble Pals Learning** in the channel list):
   ```sh
   cp ALL_Channel/007-pebble-pals-learning/ytauto-channel.json config/channels/pebble-pals-learning.json
   bin/ytauto channel auth pebble-pals-learning --manual
   ```
3. Try it:
```sh
bin/ytauto inbox pebble-pals-learning        # checks the scripts in scripts/
bin/ytauto make pebble-pals-learning           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
