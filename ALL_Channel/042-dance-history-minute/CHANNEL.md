# 42. Dance History Minute

Where the world's dances came from.

| | |
|---|---|
| **Channel name** | Dance History Minute |
| **Handle** | @DanceHistoryMinute (checked free on YouTube 2026-12-03; backups: @DanceHistoryMinuteHQ, @DanceHistoryMinuteTV) |
| **Group** | Dance |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-dance-history-minute` |
| **Posts** | Every day at 5:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `dance-history-minute` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Dance History Minute**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Where the world's dances came from.

Salsa, tango, ballet, hip hop: the history of the world's dances, one minute at a time.

New Short every day at 5:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
dance history, ballet, salsa, tango, hip hop history, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #DB2777, white, near-black #111827

## 5. Playlists to create

- Ballet
- Latin Dance
- Street Dance

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-dance-history-minute`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/dance-history-minute.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Dance History Minute** in the channel list):
   ```sh
   cp ALL_Channel/042-dance-history-minute/ytauto-channel.json config/channels/dance-history-minute.json
   bin/ytauto channel auth dance-history-minute --manual
   ```
3. Try it:
```sh
bin/ytauto script dance-history-minute        # Claude writes a script: read it
bin/ytauto make dance-history-minute           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Where ballet began
2. The story of tango
3. How hip hop dance started
4. What salsa means
5. Folk dances of the world
