# 93. Raaz Ki Potli

Raaz bhari kahaniyan.

| | |
|---|---|
| **Channel name** | Raaz Ki Potli |
| **Handle** | @RaazKiPotli (checked free on YouTube 2026-12-03; backups: @RaazKiPotliHQ, @RaazKiPotliTV) |
| **Group** | Stories & kahaniyan |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-raaz-ki-potli` |
| **Posts** | Every day at 9:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `raaz-ki-potli` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Raaz Ki Potli**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Raaz bhari kahaniyan.

Rahasya aur suspense wali kahaniyan, bina darr ke zyada khoon-kharabe ke.

Roz naya video, 9:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
mystery stories, suspense, rahasya, hindi kahani, thriller, hindi, hinglish, shorts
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

- Rahasya
- Suspense
- Twist

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-raaz-ki-potli`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/raaz-ki-potli.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Raaz Ki Potli** in the channel list):
   ```sh
   cp ALL_Channel/093-raaz-ki-potli/ytauto-channel.json config/channels/raaz-ki-potli.json
   bin/ytauto channel auth raaz-ki-potli --manual
   ```
3. Try it:
```sh
bin/ytauto script raaz-ki-potli        # Claude writes a script: read it
bin/ytauto make raaz-ki-potli           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Band kamre ka raaz
2. Purani haveli ki chabi
3. Gayab hua letter
4. Station ka aakhri train
5. Diary ka aakhri panna
