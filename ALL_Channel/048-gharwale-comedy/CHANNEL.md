# 48. Gharwale Comedy

Har ghar ki comedy.

| | |
|---|---|
| **Channel name** | Gharwale Comedy |
| **Handle** | @GharwaleComedy (checked free on YouTube 2026-12-03; backups: @GharwaleComedyHQ, @GharwaleComedyTV) |
| **Group** | Stand-up & comedy |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-gharwale-comedy` |
| **Posts** | Every day at 8:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `gharwale-comedy` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Gharwale Comedy**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Har ghar ki comedy.

Mummy, papa, chacha, bua: Indian family ki relatable aur mazedaar baatein.

Roz naya video, 8:30 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
desi family, family comedy, indian parents, relatable, hindi comedy, hindi, hinglish, shorts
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

- Mummy
- Papa
- Rishtedaar

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-gharwale-comedy`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/gharwale-comedy.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Gharwale Comedy** in the channel list):
   ```sh
   cp ALL_Channel/048-gharwale-comedy/ytauto-channel.json config/channels/gharwale-comedy.json
   bin/ytauto channel auth gharwale-comedy --manual
   ```
3. Try it:
```sh
bin/ytauto script gharwale-comedy        # Claude writes a script: read it
bin/ytauto make gharwale-comedy           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Mummy ka "ek minute"
2. Papa aur AC ka remote
3. Rishtedaar ka "beta kya karte ho"
4. Ghar ka WiFi password
5. Shaadi mein khaana
