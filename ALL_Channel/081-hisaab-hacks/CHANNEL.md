# 81. Hisaab Hacks

One maths shortcut a day.

| | |
|---|---|
| **Channel name** | Hisaab Hacks |
| **Handle** | @HisaabHacks (checked free on YouTube 2026-12-03; backups: @HisaabHacksHQ, @HisaabHacksTV) |
| **Group** | Study & GK |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-hisaab-hacks` |
| **Posts** | Every day at 9:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `hisaab-hacks` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Hisaab Hacks**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One maths shortcut a day.

Mental maths tricks and shortcuts to calculate faster in exams and daily life.

New Short every day at 9:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
maths tricks, mental maths, vedic maths, calculation tricks, shortcuts, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #1D4ED8, white, near-black #111827

## 5. Playlists to create

- Multiplication
- Squares
- Percentages

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-hisaab-hacks`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/hisaab-hacks.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Hisaab Hacks** in the channel list):
   ```sh
   cp ALL_Channel/081-hisaab-hacks/ytauto-channel.json config/channels/hisaab-hacks.json
   bin/ytauto channel auth hisaab-hacks --manual
   ```
3. Try it:
```sh
bin/ytauto script hisaab-hacks        # Claude writes a script: read it
bin/ytauto make hisaab-hacks           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Multiply by 11 trick
2. Square numbers ending in 5
3. Quick percentages
4. Divisibility rules
5. Multiply by 9 on fingers
