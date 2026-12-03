# 66. Asana Aangan

One yoga pose a day.

| | |
|---|---|
| **Channel name** | Asana Aangan |
| **Handle** | @AsanaAangan (checked free on YouTube 2026-12-03; backups: @AsanaAanganHQ, @AsanaAanganTV) |
| **Group** | Health & fitness |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-asana-aangan` |
| **Posts** | You film these videos (ytauto can't make them); aim for 3–5 a week |
| **ytauto name** | `asana-aangan` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Asana Aangan**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One yoga pose a day.

Gentle yoga poses and breathing for beginners, done slowly and safely.

New videos every week.
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
yoga, yoga for beginners, asanas, breathing, flexibility, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0891B2, white, near-black #111827

## 5. Playlists to create

- Poses
- Breathing
- Morning Yoga

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-asana-aangan`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/asana-aangan.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Asana Aangan** in the channel list):
   ```sh
   cp ALL_Channel/066-asana-aangan/ytauto-channel.json config/channels/asana-aangan.json
   bin/ytauto channel auth asana-aangan --manual
   ```
3. Try it:
This channel needs real footage, so ytauto does not make its videos and its config has no posting slot.
Film each video (vertical 1080×1920, under 60 s for Shorts), then upload it, optionally scheduled:
```sh
bin/ytauto upload asana-aangan my-video.mp4 --title "..." --tags "..." --publish-at 2026-12-10T17:30
```

## 8. Video ideas to film

1. Tadasana
2. Balasana
3. Cat-cow
4. Deep breathing
5. Sun salutation basics
