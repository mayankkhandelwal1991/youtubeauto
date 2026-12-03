# 28. Final Over Rewind

Great moments from cricket World Cups.

| | |
|---|---|
| **Channel name** | Final Over Rewind |
| **Handle** | @FinalOverRewind (checked free on YouTube 2026-12-03; backups: @FinalOverRewindHQ, @FinalOverRewindTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-final-over-rewind` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `final-over-rewind` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Final Over Rewind**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Great moments from cricket World Cups.

Every cricket World Cup has its stories. We tell them, one minute at a time.

New Short every day at 2:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
cricket world cup, world cup history, cricket history, odi world cup, t20 world cup, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #15803D, white, near-black #111827

## 5. Playlists to create

- ODI World Cups
- T20 World Cups
- Finals

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-final-over-rewind`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/final-over-rewind.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Final Over Rewind** in the channel list):
   ```sh
   cp ALL_Channel/028-final-over-rewind/ytauto-channel.json config/channels/final-over-rewind.json
   bin/ytauto channel auth final-over-rewind --manual
   ```
3. Try it:
```sh
bin/ytauto script final-over-rewind        # Claude writes a script: read it
bin/ytauto make final-over-rewind           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The first World Cup in 1975
2. The first T20 World Cup in 2007
3. Famous World Cup finals
4. Upsets in World Cup history
5. How the World Cup trophy looks
