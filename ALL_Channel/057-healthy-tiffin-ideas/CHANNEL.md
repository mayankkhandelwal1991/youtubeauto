# 57. Healthy Tiffin Ideas

Healthy lunch box ideas every day.

| | |
|---|---|
| **Channel name** | Healthy Tiffin Ideas |
| **Handle** | @HealthyTiffinIdeas (checked free on YouTube 2026-12-03; backups: @HealthyTiffinIdeasHQ, @HealthyTiffinIdeasTV) |
| **Group** | Cooking & food |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-healthy-tiffin-ideas` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `healthy-tiffin-ideas` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Healthy Tiffin Ideas**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Healthy lunch box ideas every day.

Easy, healthy tiffin ideas for school and office that stay fresh till lunch.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
tiffin ideas, lunch box, healthy recipes, kids lunch, office lunch, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #EA580C, white, near-black #111827

## 5. Playlists to create

- Kids Tiffin
- Office Tiffin
- Quick Prep

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-healthy-tiffin-ideas`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/healthy-tiffin-ideas.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Healthy Tiffin Ideas** in the channel list):
   ```sh
   cp ALL_Channel/057-healthy-tiffin-ideas/ytauto-channel.json config/channels/healthy-tiffin-ideas.json
   bin/ytauto channel auth healthy-tiffin-ideas --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload healthy-tiffin-ideas my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T21:00
```

## 8. Video ideas to film

1. Paneer wrap
2. Vegetable upma
3. Sprouts salad
4. Stuffed paratha
5. Fruit box ideas
