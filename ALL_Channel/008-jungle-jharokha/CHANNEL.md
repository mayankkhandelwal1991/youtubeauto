# 8. Jungle Jharokha

Weird and wonderful animal facts, every day.

| | |
|---|---|
| **Channel name** | Jungle Jharokha |
| **Handle** | @JungleJharokha (checked free on YouTube 2026-12-03; backups: @JungleJharokhaHQ, @JungleJharokhaTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-jungle-jharokha` |
| **Posts** | Every day at 6:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `jungle-jharokha` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Jungle Jharokha**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The animal kingdom is full of surprises.

Weird bodies, clever tricks and amazing records from animals around the world, from the deep ocean to the jungle, in under a minute.

New Short every day at 6:00 PM (IST).
Subscribe for your daily animal fact.

Which animal should we cover next? Tell us in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
animals, animal facts, wildlife, nature, ocean animals, wild animals, amazing animals, did you know, shorts, zoology
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Jungle green #166534, leaf #84CC16, white

## 5. Playlists to create

- Ocean Animals
- Jungle Animals
- Animal Records
- Weird Animals

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-jungle-jharokha`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/jungle-jharokha.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Jungle Jharokha** in the channel list):
   ```sh
   cp ALL_Channel/008-jungle-jharokha/ytauto-channel.json config/channels/jungle-jharokha.json
   bin/ytauto channel auth jungle-jharokha --manual
   ```
3. Try it:
```sh
bin/ytauto inbox jungle-jharokha        # checks the scripts in scripts/
bin/ytauto make jungle-jharokha           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
