# 68. Thali Truths

Food myths, checked.

| | |
|---|---|
| **Channel name** | Thali Truths |
| **Handle** | @ThaliTruths (checked free on YouTube 2026-12-03; backups: @ThaliTruthsHQ, @ThaliTruthsTV) |
| **Group** | Health & fitness |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-thali-truths` |
| **Posts** | Every day at 8:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `thali-truths` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Thali Truths**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Food myths, checked.

Common nutrition myths and what the evidence actually says. Not medical advice.

New Short every day at 8:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
nutrition, diet myths, healthy eating, food facts, nutrition facts, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #0891B2, white, near-black #111827

## 5. Playlists to create

- Myths
- Food Facts
- Labels

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-thali-truths`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/thali-truths.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Thali Truths** in the channel list):
   ```sh
   cp ALL_Channel/068-thali-truths/ytauto-channel.json config/channels/thali-truths.json
   bin/ytauto channel auth thali-truths --manual
   ```
3. Try it:
```sh
bin/ytauto script thali-truths        # Claude writes a script: read it
bin/ytauto make thali-truths           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Is brown sugar healthier
2. Do carbs make you fat
3. How to read a food label
4. Are all fats bad
5. Fresh vs frozen vegetables
