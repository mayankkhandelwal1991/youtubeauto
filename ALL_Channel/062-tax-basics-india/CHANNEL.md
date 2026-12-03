# 62. Tax Basics India

Indian income tax concepts, made simple.

| | |
|---|---|
| **Channel name** | Tax Basics India |
| **Handle** | @TaxBasicsIndia (checked free on YouTube 2026-12-03; backups: @TaxBasicsIndiaHQ, @TaxBasicsIndiaTV) |
| **Group** | Money |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-tax-basics-india` |
| **Posts** | Every day at 11:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `tax-basics-india` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Tax Basics India**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Indian income tax concepts, made simple.

What PAN, ITR, TDS and tax slabs mean, explained simply. Rules change: always check the latest from the income tax department.

New Short every day at 11:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
income tax, itr, tds, pan card, tax basics, shorts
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

- Basics
- Filing
- Terms

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-tax-basics-india`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/tax-basics-india.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Tax Basics India** in the channel list):
   ```sh
   cp ALL_Channel/062-tax-basics-india/ytauto-channel.json config/channels/tax-basics-india.json
   bin/ytauto channel auth tax-basics-india --manual
   ```
3. Try it:
```sh
bin/ytauto script tax-basics-india        # Claude writes a script: read it
bin/ytauto make tax-basics-india           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. What TDS means
2. What an ITR is
3. Old vs new tax regime: the idea
4. What Form 16 is
5. Why PAN is needed
