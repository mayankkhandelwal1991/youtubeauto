# 88. Phrase Pitara

English idioms and what they really mean.

| | |
|---|---|
| **Channel name** | Phrase Pitara |
| **Handle** | @PhrasePitara (checked free on YouTube 2026-12-03; backups: @PhrasePitaraHQ, @PhrasePitaraTV) |
| **Group** | Learn English |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-phrase-pitara` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `phrase-pitara` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Phrase Pitara**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
English idioms and what they really mean.

Common English idioms, their meanings and where they came from.

New Short every day at 2:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
english idioms, idioms, phrases, learn english, vocabulary, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #4338CA, white, near-black #111827

## 5. Playlists to create

- Everyday Idioms
- Work Idioms
- Origins

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-phrase-pitara`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/phrase-pitara.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Phrase Pitara** in the channel list):
   ```sh
   cp ALL_Channel/088-phrase-pitara/ytauto-channel.json config/channels/phrase-pitara.json
   bin/ytauto channel auth phrase-pitara --manual
   ```
3. Try it:
```sh
bin/ytauto script phrase-pitara        # Claude writes a script: read it
bin/ytauto make phrase-pitara           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Break the ice
2. Once in a blue moon
3. Bite the bullet
4. Hit the nail on the head
5. Under the weather
