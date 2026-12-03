# 87. Grammar in 60

English grammar, one rule a minute.

| | |
|---|---|
| **Channel name** | Grammar in 60 |
| **Handle** | @GrammarIn60 (checked free on YouTube 2026-12-03; backups: @GrammarIn60HQ, @GrammarIn60TV) |
| **Group** | Learn English |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-grammar-in-60` |
| **Posts** | Every day at 1:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `grammar-in-60` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Grammar in 60**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
English grammar, one rule a minute.

Tenses, articles, prepositions: grammar rules made simple with examples.

New Short every day at 1:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
english grammar, grammar rules, tenses, learn english, english lessons, shorts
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

- Tenses
- Articles
- Prepositions

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-grammar-in-60`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/grammar-in-60.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Grammar in 60** in the channel list):
   ```sh
   cp ALL_Channel/087-grammar-in-60/ytauto-channel.json config/channels/grammar-in-60.json
   bin/ytauto channel auth grammar-in-60 --manual
   ```
3. Try it:
```sh
bin/ytauto script grammar-in-60        # Claude writes a script: read it
bin/ytauto make grammar-in-60           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. A vs an
2. Since vs for
3. Present perfect explained
4. In, on, at
5. Their, there, they're
