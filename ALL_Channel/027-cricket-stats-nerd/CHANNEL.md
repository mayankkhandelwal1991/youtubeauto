# 27. Cricket Stats Nerd

Cricket explained with numbers.

| | |
|---|---|
| **Channel name** | Cricket Stats Nerd |
| **Handle** | @CricketStatsNerd (checked free on YouTube 2026-12-03; backups: @CricketStatsNerdHQ, @CricketStatsNerdTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-cricket-stats-nerd` |
| **Posts** | Every day at 1:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `cricket-stats-nerd` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cricket Stats Nerd**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Cricket explained with numbers.

Strike rate, economy, averages: what cricket numbers mean and how to read a scorecard.

New Short every day at 1:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
cricket stats, batting average, strike rate, scorecard, cricket analytics, shorts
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

- Stats Explained
- Scorecards
- Numbers

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cricket-stats-nerd`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cricket-stats-nerd.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cricket Stats Nerd** in the channel list):
   ```sh
   cp ALL_Channel/027-cricket-stats-nerd/ytauto-channel.json config/channels/cricket-stats-nerd.json
   bin/ytauto channel auth cricket-stats-nerd --manual
   ```
3. Try it:
```sh
bin/ytauto script cricket-stats-nerd        # Claude writes a script: read it
bin/ytauto make cricket-stats-nerd           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. What batting average means
2. Strike rate vs average
3. Bowling economy explained
4. How to read a scorecard
5. What net run rate is
