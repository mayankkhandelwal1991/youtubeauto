# 36. Popcorn Plan Aaj

Aaj kya dekhein? Hum batayenge.

| | |
|---|---|
| **Channel name** | Popcorn Plan Aaj |
| **Handle** | @PopcornPlanAaj (checked free on YouTube 2026-12-03; backups: @PopcornPlanAajHQ, @PopcornPlanAajTV) |
| **Group** | Movies & cinema |
| **Language** | Hinglish (Hindi in Roman letters) |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-popcorn-plan-aaj` |
| **Posts** | Every day at 8:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `popcorn-plan-aaj` |

> **Hinglish channel.** Scripts are Hindi in Roman letters, because the video font has no Devanagari. For Hindi script, set `video.font` to a Devanagari font such as Noto Sans Devanagari.

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Popcorn Plan Aaj**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Aaj kya dekhein? Hum batayenge.

Genre ke hisaab se film aur series dekhne ke ideas, bina spoiler ke.

Roz naya video, 8:30 AM (IST).
Subscribe karein aur comment mein batayein agla video kis par chahiye.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
movie recommendations, what to watch, web series, movie suggestions, hindi, hindi, hinglish, shorts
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

- Comedy Picks
- Thriller Picks
- Family Picks

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **Hindi**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-popcorn-plan-aaj`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/popcorn-plan-aaj.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Popcorn Plan Aaj** in the channel list):
   ```sh
   cp ALL_Channel/036-popcorn-plan-aaj/ytauto-channel.json config/channels/popcorn-plan-aaj.json
   bin/ytauto channel auth popcorn-plan-aaj --manual
   ```
3. Try it:
```sh
bin/ytauto script popcorn-plan-aaj        # Claude writes a script: read it
bin/ytauto make popcorn-plan-aaj           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Family ke saath dekhne layak filmon ke type
2. Thriller pasand hai to kya dekhein
3. Feel-good movie night ideas
4. Bina spoiler review kaise dekhein
5. Movie night setup tips
