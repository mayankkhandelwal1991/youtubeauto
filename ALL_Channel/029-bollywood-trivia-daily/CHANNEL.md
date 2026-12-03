# 29. Bollywood Trivia Daily

Bollywood ke anokhe facts.

| | |
|---|---|
| **Channel name** | Bollywood Trivia Daily |
| **Handle** | @BollywoodTriviaDaily (checked free on YouTube 2026-12-03; backups: @BollywoodTriviaDailyHQ, @BollywoodTriviaDailyTV) |
| **Group** | Movies & cinema |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-bollywood-trivia-daily` |
| **Posts** | Every day at 4:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `bollywood-trivia-daily` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Bollywood Trivia Daily**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Bollywood ke anokhe facts.

Filmon, gaano aur sitaaron ke peeche ke kisse, jo shayad aapko nahi pata.

Roz naya video, 4:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
bollywood, bollywood facts, hindi movies, film trivia, bollywood trivia, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #B91C1C, white, near-black #111827

## 5. Playlists to create

- Movie Facts
- Song Facts
- Star Facts

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-bollywood-trivia-daily`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/bollywood-trivia-daily.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Bollywood Trivia Daily** in the channel list):
   ```sh
   cp ALL_Channel/029-bollywood-trivia-daily/ytauto-channel.json config/channels/bollywood-trivia-daily.json
   bin/ytauto channel auth bollywood-trivia-daily --manual
   ```
3. Try it:
```sh
bin/ytauto script bollywood-trivia-daily        # Claude writes a script: read it
bin/ytauto make bollywood-trivia-daily           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Pehli Hindi talkie film
2. Filmfare awards ki shuruaat
3. Gaane film mein kyun hote hain
4. Playback singing kya hai
5. Hindi cinema ka 100 saal ka safar
