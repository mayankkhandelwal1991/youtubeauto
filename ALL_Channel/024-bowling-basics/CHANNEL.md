# 24. Bowling Basics

Learn to bowl better, one tip a day.

| | |
|---|---|
| **Channel name** | Bowling Basics |
| **Handle** | @BowlingBasics (checked free on YouTube 2026-12-03; backups: @BowlingBasicsHQ, @BowlingBasicsTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-bowling-basics` |
| **Posts** | Every day at 8:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `bowling-basics` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Bowling Basics**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Learn to bowl better, one tip a day.

Grips, run-ups and the basics of pace and spin bowling, explained simply for beginners.

New Short every day at 8:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
bowling tips, cricket bowling, spin bowling, fast bowling, cricket coaching, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #15803D, white, near-black #111827

## 5. Playlists to create

- Pace Bowling
- Spin Bowling
- Basics

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-bowling-basics`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/bowling-basics.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Bowling Basics** in the channel list):
   ```sh
   cp ALL_Channel/024-bowling-basics/ytauto-channel.json config/channels/bowling-basics.json
   bin/ytauto channel auth bowling-basics --manual
   ```
3. Try it:
```sh
bin/ytauto script bowling-basics        # Claude writes a script: read it
bin/ytauto make bowling-basics           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. How to hold the ball for swing
2. Off spin vs leg spin
3. A smooth run-up
4. Why bowlers aim for the top of off stump
5. What a yorker is
