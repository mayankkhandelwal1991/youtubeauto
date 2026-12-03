# 75. Thumb Warrior Tips

Get better at mobile games.

| | |
|---|---|
| **Channel name** | Thumb Warrior Tips |
| **Handle** | @ThumbWarriorTips (checked free on YouTube 2026-12-03; backups: @ThumbWarriorTipsHQ, @ThumbWarriorTipsTV) |
| **Group** | Gaming |
| **Language** | English |
| **Category** | Gaming |
| **Google Cloud project** | `yt-thumb-warrior-tips` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `thumb-warrior-tips` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Thumb Warrior Tips**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Get better at mobile games.

Tips, settings and strategy for popular mobile game genres, with your own gameplay.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
mobile gaming, gaming tips, gameplay, gamer, mobile games, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #7C3AED, white, near-black #111827

## 5. Playlists to create

- Settings
- Strategy
- Gameplay

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Gaming**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-thumb-warrior-tips`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/thumb-warrior-tips.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Thumb Warrior Tips** in the channel list):
   ```sh
   cp ALL_Channel/075-thumb-warrior-tips/ytauto-channel.json config/channels/thumb-warrior-tips.json
   bin/ytauto channel auth thumb-warrior-tips --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload thumb-warrior-tips my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T13:00
```

## 8. Video ideas to film

1. Best graphics settings for smooth play
2. Sensitivity settings
3. Battery saving while gaming
4. Strategy basics
5. Gaming posture
