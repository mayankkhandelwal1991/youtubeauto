# 99. Asli Ya Nakli Facts

Myth or fact? Find out in 60 seconds.

| | |
|---|---|
| **Channel name** | Asli Ya Nakli Facts |
| **Handle** | @AsliYaNakliFacts (checked free on YouTube 2026-12-03; backups: @AsliYaNakliFactsHQ, @AsliYaNakliFactsTV) |
| **Group** | Mysteries & myths |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-asli-ya-nakli-facts` |
| **Posts** | Every day at 1:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `asli-ya-nakli-facts` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Asli Ya Nakli Facts**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Myth or fact? Find out in 60 seconds.

Popular beliefs put to the test with real evidence.

New Short every day at 1:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
myth or fact, myths busted, facts, science, did you know, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #334155, white, near-black #111827

## 5. Playlists to create

- Body Myths
- Animal Myths
- History Myths

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-asli-ya-nakli-facts`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/asli-ya-nakli-facts.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Asli Ya Nakli Facts** in the channel list):
   ```sh
   cp ALL_Channel/099-asli-ya-nakli-facts/ytauto-channel.json config/channels/asli-ya-nakli-facts.json
   bin/ytauto channel auth asli-ya-nakli-facts --manual
   ```
3. Try it:
```sh
bin/ytauto script asli-ya-nakli-facts        # Claude writes a script: read it
bin/ytauto make asli-ya-nakli-facts           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Goldfish have 3-second memories
2. We use 10 percent of our brain
3. Lightning never strikes twice
4. Bulls hate red
5. Cracking knuckles causes arthritis
