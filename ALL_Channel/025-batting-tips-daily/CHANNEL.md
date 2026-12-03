# 25. Batting Tips Daily

One batting tip every day.

| | |
|---|---|
| **Channel name** | Batting Tips Daily |
| **Handle** | @BattingTipsDaily (checked free on YouTube 2026-12-03; backups: @BattingTipsDailyHQ, @BattingTipsDailyTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-batting-tips-daily` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `batting-tips-daily` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Batting Tips Daily**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One batting tip every day.

Stance, footwork, shot selection and the mental game, explained for young and club cricketers.

New Short every day at 10:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
batting tips, cricket batting, cricket coaching, cover drive, cricket skills, shorts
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

- Basics
- Shots
- Mindset

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-batting-tips-daily`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/batting-tips-daily.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Batting Tips Daily** in the channel list):
   ```sh
   cp ALL_Channel/025-batting-tips-daily/ytauto-channel.json config/channels/batting-tips-daily.json
   bin/ytauto channel auth batting-tips-daily --manual
   ```
3. Try it:
```sh
bin/ytauto script batting-tips-daily        # Claude writes a script: read it
bin/ytauto make batting-tips-daily           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. A good batting stance
2. Front-foot vs back-foot
3. Playing the cover drive
4. Judging which balls to leave
5. Calling for runs
