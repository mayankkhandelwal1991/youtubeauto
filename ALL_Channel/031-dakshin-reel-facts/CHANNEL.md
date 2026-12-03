# 31. Dakshin Reel Facts

Facts about Tamil, Telugu, Malayalam and Kannada films.

| | |
|---|---|
| **Channel name** | Dakshin Reel Facts |
| **Handle** | @DakshinReelFacts (checked free on YouTube 2026-12-03; backups: @DakshinReelFactsHQ, @DakshinReelFactsTV) |
| **Group** | Movies & cinema |
| **Language** | English |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-dakshin-reel-facts` |
| **Posts** | Every day at 7:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `dakshin-reel-facts` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Dakshin Reel Facts**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Facts about Tamil, Telugu, Malayalam and Kannada films.

The history and fun facts of South Indian cinema, its industries and its biggest moments.

New Short every day at 7:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
south indian movies, tollywood, kollywood, mollywood, sandalwood, shorts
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

- Industries
- History
- Fun Facts

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-dakshin-reel-facts`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/dakshin-reel-facts.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Dakshin Reel Facts** in the channel list):
   ```sh
   cp ALL_Channel/031-dakshin-reel-facts/ytauto-channel.json config/channels/dakshin-reel-facts.json
   bin/ytauto channel auth dakshin-reel-facts --manual
   ```
3. Try it:
```sh
bin/ytauto script dakshin-reel-facts        # Claude writes a script: read it
bin/ytauto make dakshin-reel-facts           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The first Telugu talkie
2. Kollywood, Tollywood: where the names come from
3. How dubbing works
4. Famous South Indian studios
5. Why South films are released in many languages
