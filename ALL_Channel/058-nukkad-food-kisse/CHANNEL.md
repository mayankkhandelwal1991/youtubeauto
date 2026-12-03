# 58. Nukkad Food Kisse

The stories behind India's street food.

| | |
|---|---|
| **Channel name** | Nukkad Food Kisse |
| **Handle** | @NukkadFoodKisse (checked free on YouTube 2026-12-03; backups: @NukkadFoodKisseHQ, @NukkadFoodKisseTV) |
| **Group** | Cooking & food |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-nukkad-food-kisse` |
| **Posts** | Every day at 10:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `nukkad-food-kisse` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Nukkad Food Kisse**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The stories behind India's street food.

Pani puri, vada pav, momos, chaat: where street food came from and how it spread.

New Short every day at 10:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
street food, indian street food, food history, chaat, vada pav, shorts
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

- Snacks
- Cities
- History

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-nukkad-food-kisse`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/nukkad-food-kisse.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Nukkad Food Kisse** in the channel list):
   ```sh
   cp ALL_Channel/058-nukkad-food-kisse/ytauto-channel.json config/channels/nukkad-food-kisse.json
   bin/ytauto channel auth nukkad-food-kisse --manual
   ```
3. Try it:
```sh
bin/ytauto script nukkad-food-kisse        # Claude writes a script: read it
bin/ytauto make nukkad-food-kisse           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The story of vada pav
2. Pani puri's many names
3. How momos came to India
4. Chaat explained
5. Kathi roll's history
