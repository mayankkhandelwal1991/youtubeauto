# 30. Reel Ke Peeche

What happened behind the camera.

| | |
|---|---|
| **Channel name** | Reel Ke Peeche |
| **Handle** | @ReelKePeeche (checked free on YouTube 2026-12-03; backups: @ReelKePeecheHQ, @ReelKePeecheTV) |
| **Group** | Movies & cinema |
| **Language** | English |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-reel-ke-peeche` |
| **Posts** | Every day at 5:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `reel-ke-peeche` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Reel Ke Peeche**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
What happened behind the camera.

How famous films were made: sets, effects, sound and the people you never see on screen.

New Short every day at 5:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
movie facts, behind the scenes, film trivia, hollywood, filmmaking, shorts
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

- Effects
- Sound
- Sets

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-reel-ke-peeche`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/reel-ke-peeche.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Reel Ke Peeche** in the channel list):
   ```sh
   cp ALL_Channel/030-reel-ke-peeche/ytauto-channel.json config/channels/reel-ke-peeche.json
   bin/ytauto channel auth reel-ke-peeche --manual
   ```
3. Try it:
```sh
bin/ytauto script reel-ke-peeche        # Claude writes a script: read it
bin/ytauto make reel-ke-peeche           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. How green screens work
2. What a Foley artist does
3. Why films use 24 frames a second
4. What a film director actually does
5. How movie sound is recorded
