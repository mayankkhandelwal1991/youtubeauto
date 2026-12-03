# 55. Kitchen Jugaad Ghar

One kitchen trick a day.

| | |
|---|---|
| **Channel name** | Kitchen Jugaad Ghar |
| **Handle** | @KitchenJugaadGhar (checked free on YouTube 2026-12-03; backups: @KitchenJugaadGharHQ, @KitchenJugaadGharTV) |
| **Group** | Cooking & food |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-kitchen-jugaad-ghar` |
| **Posts** | Every day at 7:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `kitchen-jugaad-ghar` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Kitchen Jugaad Ghar**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One kitchen trick a day.

Smart, simple kitchen tricks to save time, money and food.

New Short every day at 7:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
kitchen hacks, cooking tips, kitchen tips, food storage, cooking hacks, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #EA580C, white, near-black #111827

## 5. Playlists to create

- Storage
- Cleaning
- Cooking

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-kitchen-jugaad-ghar`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/kitchen-jugaad-ghar.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Kitchen Jugaad Ghar** in the channel list):
   ```sh
   cp ALL_Channel/055-kitchen-jugaad-ghar/ytauto-channel.json config/channels/kitchen-jugaad-ghar.json
   bin/ytauto channel auth kitchen-jugaad-ghar --manual
   ```
3. Try it:
```sh
bin/ytauto script kitchen-jugaad-ghar        # Claude writes a script: read it
bin/ytauto make kitchen-jugaad-ghar           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Keep coriander fresh longer
2. Peel garlic faster
3. Stop rice sticking
4. Clean a microwave with lemon
5. Store onions and potatoes apart
