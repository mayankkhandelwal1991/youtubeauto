# 46. Hasgulla Jokes

Roz ek desi joke.

| | |
|---|---|
| **Channel name** | Hasgulla Jokes |
| **Handle** | @HasgullaJokes (checked free on YouTube 2026-12-03; backups: @HasgullaJokesHQ, @HasgullaJokesTV) |
| **Group** | Stand-up & comedy |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-hasgulla-jokes` |
| **Posts** | Every day at 10:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `hasgulla-jokes` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Hasgulla Jokes**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Roz ek desi joke.

Saaf-suthre, family-friendly desi jokes. Hasna mana nahi hai.

Roz naya video, 10:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
hindi jokes, desi jokes, funny, comedy, chutkule, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #F59E0B, white, near-black #111827

## 5. Playlists to create

- Teacher Student
- Pati Patni
- Dost

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-hasgulla-jokes`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/hasgulla-jokes.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Hasgulla Jokes** in the channel list):
   ```sh
   cp ALL_Channel/046-hasgulla-jokes/ytauto-channel.json config/channels/hasgulla-jokes.json
   bin/ytauto channel auth hasgulla-jokes --manual
   ```
3. Try it:
```sh
bin/ytauto script hasgulla-jokes        # Claude writes a script: read it
bin/ytauto make hasgulla-jokes           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Teacher-student wala joke
2. Doctor aur patient
3. Dost ki party
4. Exam ka result
5. Mummy ka gussa
