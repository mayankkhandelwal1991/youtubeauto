# 10. Riddle Rickshaw

A quick riddle every day. Can you solve it before the answer?

| | |
|---|---|
| **Channel name** | Riddle Rickshaw |
| **Handle** | @RiddleRickshaw (checked free on YouTube 2026-12-03; backups: @RiddleRickshawHQ, @RiddleRickshawTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Entertainment |
| **Google Cloud project** | `yt-riddle-rickshaw` |
| **Posts** | Every day at 9:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `riddle-rickshaw` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Riddle Rickshaw**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Can you solve it before the answer appears?

Riddles, brain teasers and logic puzzles: quick, fun and good for the brain. Play along, then tell us your time in the comments.

New Short every day at 9:00 PM (IST).
Subscribe and keep your brain sharp.

Know a great riddle? Send it in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
riddles, brain teasers, puzzles, riddles with answers, logic puzzles, quiz, brain games, iq test, shorts, fun
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Black #111111, lime #A3E635, white

## 5. Playlists to create

- Easy Riddles
- Hard Riddles
- Logic Puzzles

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Entertainment**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-riddle-rickshaw`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/riddle-rickshaw.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Riddle Rickshaw** in the channel list):
   ```sh
   cp ALL_Channel/010-riddle-rickshaw/ytauto-channel.json config/channels/riddle-rickshaw.json
   bin/ytauto channel auth riddle-rickshaw --manual
   ```
3. Try it:
```sh
bin/ytauto inbox riddle-rickshaw        # checks the scripts in scripts/
bin/ytauto make riddle-rickshaw           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
