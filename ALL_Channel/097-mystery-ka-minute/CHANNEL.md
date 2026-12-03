# 97. Mystery Ka Minute

Mysteries nobody has solved yet.

| | |
|---|---|
| **Channel name** | Mystery Ka Minute |
| **Handle** | @MysteryKaMinute (checked free on YouTube 2026-12-03; backups: @MysteryKaMinuteHQ, @MysteryKaMinuteTV) |
| **Group** | Mysteries & myths |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-mystery-ka-minute` |
| **Posts** | Every day at 10:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `mystery-ka-minute` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Mystery Ka Minute**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Mysteries nobody has solved yet.

Real historical puzzles and unexplained events, told carefully with what is actually known.

New Short every day at 10:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
unsolved mysteries, mystery, history mysteries, unexplained, true stories, shorts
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

- Lost Places
- Lost People
- Strange Events

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-mystery-ka-minute`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/mystery-ka-minute.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Mystery Ka Minute** in the channel list):
   ```sh
   cp ALL_Channel/097-mystery-ka-minute/ytauto-channel.json config/channels/mystery-ka-minute.json
   bin/ytauto channel auth mystery-ka-minute --manual
   ```
3. Try it:
```sh
bin/ytauto script mystery-ka-minute        # Claude writes a script: read it
bin/ytauto make mystery-ka-minute           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The Voynich manuscript
2. The Roanoke colony
3. Easter Island statues
4. The Antikythera mechanism
5. Roopkund lake
