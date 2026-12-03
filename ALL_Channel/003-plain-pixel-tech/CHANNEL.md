# 3. Plain Pixel Tech

Everyday tech tips and explainers in plain words.

| | |
|---|---|
| **Channel name** | Plain Pixel Tech |
| **Handle** | @PlainPixelTech (checked free on YouTube 2026-12-03; backups: @PlainPixelTechHQ, @PlainPixelTechTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Science & Technology |
| **Google Cloud project** | `yt-plain-pixel-tech` |
| **Posts** | Every day at 12:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `plain-pixel-tech` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Plain Pixel Tech**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Technology explained in plain words, in under a minute.

Phone tips, internet safety, how gadgets work and the small tricks that make tech easier, for everyone, no jargon.

New Short every day at 12:00 PM (IST).
Subscribe and make your tech easier.

Stuck with something? Ask in the comments and we may make a video about it.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
tech tips, technology, smartphone tips, how it works, internet safety, gadgets, android tips, iphone tips, tech explained, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Teal #00A6A6, dark grey #1F2933, white

## 5. Playlists to create

- Phone Tips
- Internet Safety
- How It Works
- Quick Fixes

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Science & Technology**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-plain-pixel-tech`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/plain-pixel-tech.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Plain Pixel Tech** in the channel list):
   ```sh
   cp ALL_Channel/003-plain-pixel-tech/ytauto-channel.json config/channels/plain-pixel-tech.json
   bin/ytauto channel auth plain-pixel-tech --manual
   ```
3. Try it:
```sh
bin/ytauto inbox plain-pixel-tech        # checks the scripts in scripts/
bin/ytauto make plain-pixel-tech           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
