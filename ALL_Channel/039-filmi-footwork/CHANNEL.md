# 39. Filmi Footwork

Easy Bollywood moves you can learn at home.

| | |
|---|---|
| **Channel name** | Filmi Footwork |
| **Handle** | @FilmiFootwork (checked free on YouTube 2026-12-03; backups: @FilmiFootworkHQ, @FilmiFootworkTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-filmi-footwork` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `filmi-footwork` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Filmi Footwork**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Easy Bollywood moves you can learn at home.

Classic Bollywood-style moves broken down slowly, for parties, weddings and fun.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
bollywood dance, dance tutorial, indian dance, party dance, easy dance, shorts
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

- Classic Moves
- Party Moves
- Combos

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-filmi-footwork`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/filmi-footwork.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Filmi Footwork** in the channel list):
   ```sh
   cp ALL_Channel/039-filmi-footwork/ytauto-channel.json config/channels/filmi-footwork.json
   bin/ytauto channel auth filmi-footwork --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload filmi-footwork my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T13:00
```

## 8. Video ideas to film

1. Hand gestures in Bollywood dance
2. Thumka step
3. Bhangra-style shoulder move
4. Easy party combo
5. Expressions while dancing
