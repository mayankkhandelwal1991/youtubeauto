# 43. Jumpy Jelly Dance

Fun dancing for little ones.

| | |
|---|---|
| **Channel name** | Jumpy Jelly Dance |
| **Handle** | @JumpyJellyDance (checked free on YouTube 2026-12-03; backups: @JumpyJellyDanceHQ, @JumpyJellyDanceTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-jumpy-jelly-dance` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `jumpy-jelly-dance` |

> **Made for kids.** In YouTube Studio → Settings → Channel → Advanced settings, choose "Yes, set this channel as made for kids". YouTube turns off comments and personalised ads on kids content (COPPA).

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Jumpy Jelly Dance**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Fun dancing for little ones.

Simple, happy dance-alongs for young children to enjoy with a grown-up.

New videos every week.
Made for kids.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
kids dance, dance for kids, toddler dance, kids songs, preschool, shorts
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

- Animal Dances
- Freeze Dance
- Action Songs

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**, audience **Made for kids**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-jumpy-jelly-dance`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/jumpy-jelly-dance.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Jumpy Jelly Dance** in the channel list):
   ```sh
   cp ALL_Channel/043-jumpy-jelly-dance/ytauto-channel.json config/channels/jumpy-jelly-dance.json
   bin/ytauto channel auth jumpy-jelly-dance --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload jumpy-jelly-dance my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T19:00
```

## 8. Video ideas to film

1. Dance like animals
2. Freeze dance game
3. Clap and stomp
4. Shake your hands
5. Slow and fast dance
