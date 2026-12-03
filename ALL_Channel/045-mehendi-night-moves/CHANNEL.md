# 45. Mehendi Night Moves

Easy dances for weddings and sangeet nights.

| | |
|---|---|
| **Channel name** | Mehendi Night Moves |
| **Handle** | @MehendiNightMoves (checked free on YouTube 2026-12-03; backups: @MehendiNightMovesHQ, @MehendiNightMovesTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-mehendi-night-moves` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `mehendi-night-moves` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Mehendi Night Moves**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Easy dances for weddings and sangeet nights.

Simple group and couple dance ideas for family functions, weddings and sangeet.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
sangeet dance, wedding dance, couple dance, group dance, indian wedding, shorts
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

- Couple Dances
- Family Group
- Easy Steps

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-mehendi-night-moves`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/mehendi-night-moves.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Mehendi Night Moves** in the channel list):
   ```sh
   cp ALL_Channel/045-mehendi-night-moves/ytauto-channel.json config/channels/mehendi-night-moves.json
   bin/ytauto channel auth mehendi-night-moves --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload mehendi-night-moves my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T21:00
```

## 8. Video ideas to film

1. Easy couple dance steps
2. Family group dance tips
3. Entry dance ideas
4. Teaching steps to non-dancers
5. Practice plan for 2 weeks
