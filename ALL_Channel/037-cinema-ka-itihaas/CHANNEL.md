# 37. Cinema Ka Itihaas

Bharatiya cinema ki kahani.

| | |
|---|---|
| **Channel name** | Cinema Ka Itihaas |
| **Handle** | @CinemaKaItihaas (checked free on YouTube 2026-12-03; backups: @CinemaKaItihaasHQ, @CinemaKaItihaasTV) |
| **Group** | Movies & cinema |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-cinema-ka-itihaas` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `cinema-ka-itihaas` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cinema Ka Itihaas**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Bharatiya cinema ki kahani.

Raja Harishchandra se aaj tak: Indian cinema kaise bana, kaise badla.

Roz naya video, 10:00 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
indian cinema history, bollywood history, raja harishchandra, dadasaheb phalke, film history, hindi, hinglish, shorts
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

- Shuruaat
- Golden Era
- Badlaav

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cinema-ka-itihaas`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cinema-ka-itihaas.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cinema Ka Itihaas** in the channel list):
   ```sh
   cp ALL_Channel/037-cinema-ka-itihaas/ytauto-channel.json config/channels/cinema-ka-itihaas.json
   bin/ytauto channel auth cinema-ka-itihaas --manual
   ```
3. Try it:
```sh
bin/ytauto script cinema-ka-itihaas        # Claude writes a script: read it
bin/ytauto make cinema-ka-itihaas           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Dadasaheb Phalke aur pehli Indian film
2. Pehli bolti film Alam Ara
3. Colour filmon ka aana
4. Dadasaheb Phalke Award kya hai
5. Multiplex ka daur
