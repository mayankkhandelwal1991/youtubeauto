# 16. Chai Break Kahaniyan

Office ki chhoti-chhoti kahaniyan.

| | |
|---|---|
| **Channel name** | Chai Break Kahaniyan |
| **Handle** | @ChaiBreakKahaniyan (checked free on YouTube 2026-12-03; backups: @ChaiBreakKahaniyanHQ, @ChaiBreakKahaniyanTV) |
| **Group** | Office comedy & career |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Comedy |
| **Google Cloud project** | `yt-chai-break-kahaniyan` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `chai-break-kahaniyan` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Chai Break Kahaniyan**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Office ki chhoti-chhoti kahaniyan.

Chai break pe sunne layak chhoti kahaniyan: dosti, mazaak aur kabhi-kabhi ek seekh.

Roz naya video, 2:30 PM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
office stories, short stories, kahani, office life, hindi stories, hindi, hinglish, shorts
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

- Dosti
- Seekh
- Mazaak

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-chai-break-kahaniyan`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/chai-break-kahaniyan.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Chai Break Kahaniyan** in the channel list):
   ```sh
   cp ALL_Channel/016-chai-break-kahaniyan/ytauto-channel.json config/channels/chai-break-kahaniyan.json
   bin/ytauto channel auth chai-break-kahaniyan --manual
   ```
3. Try it:
```sh
bin/ytauto script chai-break-kahaniyan        # Claude writes a script: read it
bin/ytauto make chai-break-kahaniyan           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Naya joiner aur purana dost
2. Galat email jo sabko chala gaya
3. Team lunch ka bill
4. Wo project jo last minute bacha
5. Retirement ke din ki speech
