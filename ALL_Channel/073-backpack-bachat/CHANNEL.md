# 73. Backpack Bachat

Travel more, spend less.

| | |
|---|---|
| **Channel name** | Backpack Bachat |
| **Handle** | @BackpackBachat (checked free on YouTube 2026-12-03; backups: @BackpackBachatHQ, @BackpackBachatTV) |
| **Group** | Travel |
| **Language** | English |
| **Category** | Travel & Events |
| **Google Cloud project** | `yt-backpack-bachat` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `backpack-bachat` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Backpack Bachat**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Travel more, spend less.

Practical tips for cheaper trains, stays and food while travelling in India and abroad.

New Short every day at 10:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
budget travel, travel tips, cheap travel, backpacking, travel hacks, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0284C7, white, near-black #111827

## 5. Playlists to create

- Booking
- Packing
- Saving

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Travel & Events**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-backpack-bachat`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/backpack-bachat.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Backpack Bachat** in the channel list):
   ```sh
   cp ALL_Channel/073-backpack-bachat/ytauto-channel.json config/channels/backpack-bachat.json
   bin/ytauto channel auth backpack-bachat --manual
   ```
3. Try it:
```sh
bin/ytauto script backpack-bachat        # Claude writes a script: read it
bin/ytauto make backpack-bachat           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Book trains early
2. Pack light
3. Travel off-season
4. Eat where locals eat
5. Carry a reusable bottle
