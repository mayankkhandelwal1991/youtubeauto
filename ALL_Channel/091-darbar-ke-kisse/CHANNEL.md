# 91. Darbar Ke Kisse

Birbal ki chaturai ke kisse.

| | |
|---|---|
| **Channel name** | Darbar Ke Kisse |
| **Handle** | @DarbarKeKisse (checked free on YouTube 2026-12-03; backups: @DarbarKeKisseHQ, @DarbarKeKisseTV) |
| **Group** | Stories & kahaniyan |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-darbar-ke-kisse` |
| **Posts** | Every day at 7:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `darbar-ke-kisse` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Darbar Ke Kisse**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Birbal ki chaturai ke kisse.

Akbar-Birbal ki mashhoor lok kahaniyan: buddhi, mazaak aur seekh.

Roz naya video, 7:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
akbar birbal, birbal stories, hindi kahani, lok katha, kids stories, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #9333EA, white, near-black #111827

## 5. Playlists to create

- Chaturai
- Mazaak
- Seekh

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-darbar-ke-kisse`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/darbar-ke-kisse.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Darbar Ke Kisse** in the channel list):
   ```sh
   cp ALL_Channel/091-darbar-ke-kisse/ytauto-channel.json config/channels/darbar-ke-kisse.json
   bin/ytauto channel auth darbar-ke-kisse --manual
   ```
3. Try it:
```sh
bin/ytauto script darbar-ke-kisse        # Claude writes a script: read it
bin/ytauto make darbar-ke-kisse           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Sabse bada kaun
2. Kitne kauwe
3. Birbal ki khichdi
4. Aadha inaam
5. Ulti ganga
