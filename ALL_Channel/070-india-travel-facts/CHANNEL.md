# 70. India Travel Facts

Amazing facts about India's places.

| | |
|---|---|
| **Channel name** | India Travel Facts |
| **Handle** | @IndiaTravelFacts (checked free on YouTube 2026-12-03; backups: @IndiaTravelFactsHQ, @IndiaTravelFactsTV) |
| **Group** | Travel |
| **Language** | English |
| **Category** | Travel & Events |
| **Google Cloud project** | `yt-india-travel-facts` |
| **Posts** | Every day at 10:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `india-travel-facts` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **India Travel Facts**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Amazing facts about India's places.

Forts, rivers, mountains and cities: fascinating facts about places across India.

New Short every day at 10:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
india travel, incredible india, travel facts, places in india, tourism, shorts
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

- Forts
- Nature
- Cities

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Travel & Events**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-india-travel-facts`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/india-travel-facts.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **India Travel Facts** in the channel list):
   ```sh
   cp ALL_Channel/070-india-travel-facts/ytauto-channel.json config/channels/india-travel-facts.json
   bin/ytauto channel auth india-travel-facts --manual
   ```
3. Try it:
```sh
bin/ytauto script india-travel-facts        # Claude writes a script: read it
bin/ytauto make india-travel-facts           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. India's highest motorable roads
2. The Thar desert
3. Kerala's backwaters
4. The forts of Rajasthan
5. Living root bridges of Meghalaya
