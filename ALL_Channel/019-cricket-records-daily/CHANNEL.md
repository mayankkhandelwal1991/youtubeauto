# 19. Cricket Records Daily

One amazing cricket record every day.

| | |
|---|---|
| **Channel name** | Cricket Records Daily |
| **Handle** | @CricketRecordsDaily (checked free on YouTube 2026-12-03; backups: @CricketRecordsDailyHQ, @CricketRecordsDailyTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-cricket-records-daily` |
| **Posts** | Every day at 7:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `cricket-records-daily` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cricket Records Daily**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One amazing cricket record every day.

Batting, bowling and fielding records from Test, ODI and T20 cricket, explained simply.

New Short every day at 7:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
cricket, cricket records, cricket facts, test cricket, odi, t20, shorts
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

- Batting Records
- Bowling Records
- Fielding Records

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cricket-records-daily`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cricket-records-daily.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cricket Records Daily** in the channel list):
   ```sh
   cp ALL_Channel/019-cricket-records-daily/ytauto-channel.json config/channels/cricket-records-daily.json
   bin/ytauto channel auth cricket-records-daily --manual
   ```
3. Try it:
```sh
bin/ytauto script cricket-records-daily        # Claude writes a script: read it
bin/ytauto make cricket-records-daily           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The highest individual Test score
2. Most wickets in Test cricket
3. The fastest ODI century
4. Hat-tricks in World Cups
5. Most catches by a fielder
