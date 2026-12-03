# 15. Interview Ki Taiyari

Job interview crack karne ke tips.

| | |
|---|---|
| **Channel name** | Interview Ki Taiyari |
| **Handle** | @InterviewKiTaiyari (checked free on YouTube 2026-12-03; backups: @InterviewKiTaiyariHQ, @InterviewKiTaiyariTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-interview-ki-taiyari` |
| **Posts** | Every day at 1:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `interview-ki-taiyari` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Interview Ki Taiyari**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Job interview crack karne ke tips.

Resume se lekar HR round tak, har step ke liye practical tips jo freshers aur experienced dono ke kaam aayein.

Roz naya video, 1:00 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
job interview, interview tips, resume tips, freshers jobs, hr interview, hindi, hinglish, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0EA5E9, white, near-black #111827

## 5. Playlists to create

- Common Questions
- Resume Tips
- HR Round

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-interview-ki-taiyari`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/interview-ki-taiyari.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Interview Ki Taiyari** in the channel list):
   ```sh
   cp ALL_Channel/015-interview-ki-taiyari/ytauto-channel.json config/channels/interview-ki-taiyari.json
   bin/ytauto channel auth interview-ki-taiyari --manual
   ```
3. Try it:
```sh
bin/ytauto script interview-ki-taiyari        # Claude writes a script: read it
bin/ytauto make interview-ki-taiyari           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. "Tell me about yourself" ka jawab
2. Resume ki 5 galtiyan
3. Salary expectation kaise bolein
4. Weakness wale sawaal ka jawab
5. Interview ke baad follow-up
