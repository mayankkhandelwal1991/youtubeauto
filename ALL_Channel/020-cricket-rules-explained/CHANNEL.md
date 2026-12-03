# 20. Cricket Rules Explained

Every cricket rule explained in 60 seconds.

| | |
|---|---|
| **Channel name** | Cricket Rules Explained |
| **Handle** | @CricketRulesExplained (checked free on YouTube 2026-12-03; backups: @CricketRulesExplainedHQ, @CricketRulesExplainedTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-cricket-rules-explained` |
| **Posts** | Every day at 8:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `cricket-rules-explained` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cricket Rules Explained**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Every cricket rule explained in 60 seconds.

LBW, no-balls, DRS, the follow-on: the rules of cricket made simple for new fans and old.

New Short every day at 8:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
cricket rules, lbw, drs, how cricket works, cricket explained, shorts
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

- Basic Rules
- Umpiring
- Formats

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cricket-rules-explained`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cricket-rules-explained.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cricket Rules Explained** in the channel list):
   ```sh
   cp ALL_Channel/020-cricket-rules-explained/ytauto-channel.json config/channels/cricket-rules-explained.json
   bin/ytauto channel auth cricket-rules-explained --manual
   ```
3. Try it:
```sh
bin/ytauto script cricket-rules-explained        # Claude writes a script: read it
bin/ytauto make cricket-rules-explained           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. How LBW works
2. What is a free hit
3. DRS explained
4. What is the follow-on
5. Why there are 6 balls in an over
