# 49. School Wale Din

School ki yaadein, mazaak ke saath.

| | |
|---|---|
| **Channel name** | School Wale Din |
| **Handle** | @SchoolWaleDin (checked free on YouTube 2026-12-03; backups: @SchoolWaleDinHQ, @SchoolWaleDinTV) |
| **Group** | Stand-up & comedy |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-school-wale-din` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `school-wale-din` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **School Wale Din**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
School ki yaadein, mazaak ke saath.

Homework, exam, tiffin aur back bench: school life ki mazedaar yaadein.

Roz naya video, 10:00 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
school life, school memories, school comedy, nostalgia, students, hindi, hinglish, shorts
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

- Exams
- Teachers
- Tiffin

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-school-wale-din`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/school-wale-din.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **School Wale Din** in the channel list):
   ```sh
   cp ALL_Channel/049-school-wale-din/ytauto-channel.json config/channels/school-wale-din.json
   bin/ytauto channel auth school-wale-din --manual
   ```
3. Try it:
```sh
bin/ytauto script school-wale-din        # Claude writes a script: read it
bin/ytauto make school-wale-din           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Homework bhool gaye
2. Exam se ek raat pehle
3. Back bencher ki duniya
4. Tiffin share karna
5. Last bell ki khushi
