# 54. Jhatpat Rasoi Ghar

Tasty food in five minutes.

| | |
|---|---|
| **Channel name** | Jhatpat Rasoi Ghar |
| **Handle** | @JhatpatRasoiGhar (checked free on YouTube 2026-12-03; backups: @JhatpatRasoiGharHQ, @JhatpatRasoiGharTV) |
| **Group** | Cooking & food |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-jhatpat-rasoi-ghar` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `jhatpat-rasoi-ghar` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Jhatpat Rasoi Ghar**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Tasty food in five minutes.

Quick recipes for busy days: snacks, breakfasts and desserts in five minutes.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
quick recipes, 5 minute recipes, easy recipes, snacks, cooking, shorts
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

- Breakfast
- Snacks
- Desserts

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-jhatpat-rasoi-ghar`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/jhatpat-rasoi-ghar.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Jhatpat Rasoi Ghar** in the channel list):
   ```sh
   cp ALL_Channel/054-jhatpat-rasoi-ghar/ytauto-channel.json config/channels/jhatpat-rasoi-ghar.json
   bin/ytauto channel auth jhatpat-rasoi-ghar --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload jhatpat-rasoi-ghar my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T17:30
```

## 8. Video ideas to film

1. Masala toast
2. Mug cake
3. Quick poha
4. Instant chutney
5. 5-minute sandwich
