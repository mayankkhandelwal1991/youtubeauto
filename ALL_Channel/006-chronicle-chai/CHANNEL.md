# 6. Chronicle Chai

Amazing true stories from history, in 60 seconds.

| | |
|---|---|
| **Channel name** | Chronicle Chai |
| **Handle** | @ChronicleChai (checked free on YouTube 2026-12-03; backups: @ChronicleChaiHQ, @ChronicleChaiTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-chronicle-chai` |
| **Posts** | Every day at 4:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `chronicle-chai` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Chronicle Chai**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
True stories from history, told in 60 seconds.

Ancient empires, strange wars, famous people, inventions and myths that are not true, all checked and told simply.

New Short every day at 4:00 PM (IST).
Subscribe and travel back in time every day.

Which period of history should we cover next? Tell us in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
history, history facts, ancient history, world history, history shorts, historical facts, ancient egypt, wars, myths, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Deep red #7F1D1D, gold #D4A017, parchment #F5E6C8

## 5. Playlists to create

- Ancient World
- Strange Wars
- History Myths
- Famous People

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-chronicle-chai`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/chronicle-chai.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Chronicle Chai** in the channel list):
   ```sh
   cp ALL_Channel/006-chronicle-chai/ytauto-channel.json config/channels/chronicle-chai.json
   bin/ytauto channel auth chronicle-chai --manual
   ```
3. Try it:
```sh
bin/ytauto inbox chronicle-chai        # checks the scripts in scripts/
bin/ytauto make chronicle-chai           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
