# 85. English Ki Chai

Roz English bolna seekhein.

| | |
|---|---|
| **Channel name** | English Ki Chai |
| **Handle** | @EnglishKiChai (checked free on YouTube 2026-12-03; backups: @EnglishKiChaiHQ, @EnglishKiChaiTV) |
| **Group** | Learn English |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Education |
| **Google Cloud project** | `yt-english-ki-chai` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `english-ki-chai` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **English Ki Chai**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Roz English bolna seekhein.

Aam bol-chaal ki English, Hindi mein samjhaakar. Roz ek naya sentence.

Roz naya video, 10:00 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
spoken english, english speaking, learn english, english in hindi, english practice, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #4338CA, white, near-black #111827

## 5. Playlists to create

- Daily Sentences
- Office English
- Common Mistakes

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-english-ki-chai`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/english-ki-chai.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **English Ki Chai** in the channel list):
   ```sh
   cp ALL_Channel/085-english-ki-chai/ytauto-channel.json config/channels/english-ki-chai.json
   bin/ytauto channel auth english-ki-chai --manual
   ```
3. Try it:
```sh
bin/ytauto script english-ki-chai        # Claude writes a script: read it
bin/ytauto make english-ki-chai           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Introduce yourself in English
2. Office mein polite English
3. "I am agree" galti kyun hai
4. Phone par English
5. Restaurant mein order karna
