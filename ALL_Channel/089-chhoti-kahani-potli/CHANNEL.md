# 89. Chhoti Kahani Potli

Chhote bachchon ke liye pyaari kahaniyan.

| | |
|---|---|
| **Channel name** | Chhoti Kahani Potli |
| **Handle** | @ChhotiKahaniPotli (checked free on YouTube 2026-12-03; backups: @ChhotiKahaniPotliHQ, @ChhotiKahaniPotliTV) |
| **Group** | Stories & kahaniyan |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Education |
| **Google Cloud project** | `yt-chhoti-kahani-potli` |
| **Posts** | Every day at 4:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `chhoti-kahani-potli` |

> **Made for kids.** In YouTube Studio → Settings → Channel → Advanced settings, choose "Yes, set this channel as made for kids". YouTube turns off comments and personalised ads on kids content (COPPA).

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Chhoti Kahani Potli**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Chhote bachchon ke liye pyaari kahaniyan.

Seekh dene wali chhoti, pyaari kahaniyan, bachchon ke liye.

Roz naya video, 4:00 PM (IST).
Made for kids.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
kids stories, bachchon ki kahani, moral stories, hindi kahani, bedtime stories, hindi, hinglish, shorts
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

- Jaanwar
- Dosti
- Seekh

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **Hindi**, visibility **Public**, audience **Made for kids**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-chhoti-kahani-potli`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/chhoti-kahani-potli.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Chhoti Kahani Potli** in the channel list):
   ```sh
   cp ALL_Channel/089-chhoti-kahani-potli/ytauto-channel.json config/channels/chhoti-kahani-potli.json
   bin/ytauto channel auth chhoti-kahani-potli --manual
   ```
3. Try it:
```sh
bin/ytauto script chhoti-kahani-potli        # Claude writes a script: read it
bin/ytauto make chhoti-kahani-potli           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Pyaasa kauwa
2. Kachhua aur khargosh
3. Sher aur choohaa
4. Lalchi kutta
5. Chiti aur tidda
