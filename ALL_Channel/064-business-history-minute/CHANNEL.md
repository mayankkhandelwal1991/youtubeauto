# 64. Business History Minute

How famous businesses started.

| | |
|---|---|
| **Channel name** | Business History Minute |
| **Handle** | @BusinessHistoryMinute (checked free on YouTube 2026-12-03; backups: @BusinessHistoryMinuteHQ, @BusinessHistoryMinuteTV) |
| **Group** | Money |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-business-history-minute` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `business-history-minute` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Business History Minute**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
How famous businesses started.

The history of trade, money and business ideas that changed the world.

New Short every day at 2:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
business history, history of money, entrepreneurs, startups, economics, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #047857, white, near-black #111827

## 5. Playlists to create

- Money
- Trade
- Ideas

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-business-history-minute`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/business-history-minute.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Business History Minute** in the channel list):
   ```sh
   cp ALL_Channel/064-business-history-minute/ytauto-channel.json config/channels/business-history-minute.json
   bin/ytauto channel auth business-history-minute --manual
   ```
3. Try it:
```sh
bin/ytauto script business-history-minute        # Claude writes a script: read it
bin/ytauto make business-history-minute           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The history of paper money
2. The Silk Road
3. How the first bank worked
4. The invention of the credit card
5. Why companies sell shares
