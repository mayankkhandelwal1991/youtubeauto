# 59. Chai Lovers Club

Everything about chai.

| | |
|---|---|
| **Channel name** | Chai Lovers Club |
| **Handle** | @ChaiLoversClub (checked free on YouTube 2026-12-03; backups: @ChaiLoversClubHQ, @ChaiLoversClubTV) |
| **Group** | Cooking & food |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-chai-lovers-club` |
| **Posts** | Every day at 7:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `chai-lovers-club` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Chai Lovers Club**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Everything about chai.

The history, science and many styles of tea in India and the world.

New Short every day at 7:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
chai, tea, masala chai, tea facts, tea history, shorts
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

- History
- Styles
- Science

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-chai-lovers-club`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/chai-lovers-club.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Chai Lovers Club** in the channel list):
   ```sh
   cp ALL_Channel/059-chai-lovers-club/ytauto-channel.json config/channels/chai-lovers-club.json
   bin/ytauto channel auth chai-lovers-club --manual
   ```
3. Try it:
```sh
bin/ytauto script chai-lovers-club        # Claude writes a script: read it
bin/ytauto make chai-lovers-club           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. How tea came to India
2. Masala chai spices
3. Why tea turns dark
4. Cutting chai explained
5. Green tea vs black tea
