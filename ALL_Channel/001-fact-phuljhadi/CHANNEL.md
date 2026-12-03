# 1. Fact Phuljhadi

One surprising fact every day, in under a minute.

| | |
|---|---|
| **Channel name** | Fact Phuljhadi |
| **Handle** | @FactPhuljhadi (checked free on YouTube 2026-12-03; backups: @FactPhuljhadiHQ, @FactPhuljhadiTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-fact-phuljhadi` |
| **Posts** | Every day at 8:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `fact-phuljhadi` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Fact Phuljhadi**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Your daily dose of surprising, true facts, in under 60 seconds.

Every day we pick one fact about science, the human body, food, places or everyday things, and explain it simply and quickly. Learn something new with your morning tea.

New Short every day at 8:00 AM (IST).
Subscribe and turn on notifications so you never miss a fact.

Have a fact you want us to cover? Write it in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
facts, daily facts, did you know, amazing facts, interesting facts, fun facts, science facts, shorts, general knowledge, learn something new
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Navy #14213D, yellow #FCA311, white

## 5. Playlists to create

- Science Facts
- Food Facts
- Human Body Facts
- Facts About Places

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-fact-phuljhadi`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/fact-phuljhadi.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Fact Phuljhadi** in the channel list):
   ```sh
   cp ALL_Channel/001-fact-phuljhadi/ytauto-channel.json config/channels/fact-phuljhadi.json
   bin/ytauto channel auth fact-phuljhadi --manual
   ```
3. Try it:
```sh
bin/ytauto inbox fact-phuljhadi        # checks the scripts in scripts/
bin/ytauto make fact-phuljhadi           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
