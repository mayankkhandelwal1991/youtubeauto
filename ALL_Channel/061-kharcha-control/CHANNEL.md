# 61. Kharcha Control

Budgeting tips that actually work.

| | |
|---|---|
| **Channel name** | Kharcha Control |
| **Handle** | @KharchaControl (checked free on YouTube 2026-12-03; backups: @KharchaControlHQ, @KharchaControlTV) |
| **Group** | Money |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-kharcha-control` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `kharcha-control` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Kharcha Control**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Budgeting tips that actually work.

Simple ways to track spending, save more and avoid debt traps. Education, not financial advice.

New Short every day at 10:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
budgeting, saving money, money tips, personal finance, frugal living, shorts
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

- Budgeting
- Saving
- Debt

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-kharcha-control`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/kharcha-control.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Kharcha Control** in the channel list):
   ```sh
   cp ALL_Channel/061-kharcha-control/ytauto-channel.json config/channels/kharcha-control.json
   bin/ytauto channel auth kharcha-control --manual
   ```
3. Try it:
```sh
bin/ytauto script kharcha-control        # Claude writes a script: read it
bin/ytauto make kharcha-control           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The 50/30/20 rule
2. Track spending in one week
3. Why minimum payments cost more
4. Needs vs wants
5. Saving with automatic transfers
