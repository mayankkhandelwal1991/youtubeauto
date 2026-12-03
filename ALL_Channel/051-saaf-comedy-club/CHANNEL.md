# 51. Saaf Comedy Club

Funny for the whole family.

| | |
|---|---|
| **Channel name** | Saaf Comedy Club |
| **Handle** | @SaafComedyClub (checked free on YouTube 2026-12-03; backups: @SaafComedyClubHQ, @SaafComedyClubTV) |
| **Group** | Stand-up & comedy |
| **Language** | English |
| **Category** | Comedy |
| **Google Cloud project** | `yt-saaf-comedy-club` |
| **Posts** | Every day at 1:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `saaf-comedy-club` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Saaf Comedy Club**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Funny for the whole family.

Short, clean comedy: observations about everyday life that anyone can enjoy.

New Short every day at 1:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
clean comedy, family friendly, funny, observational comedy, jokes, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #F59E0B, white, near-black #111827

## 5. Playlists to create

- Everyday Life
- Tech Life
- Food

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-saaf-comedy-club`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/saaf-comedy-club.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Saaf Comedy Club** in the channel list):
   ```sh
   cp ALL_Channel/051-saaf-comedy-club/ytauto-channel.json config/channels/saaf-comedy-club.json
   bin/ytauto channel auth saaf-comedy-club --manual
   ```
3. Try it:
```sh
bin/ytauto script saaf-comedy-club        # Claude writes a script: read it
bin/ytauto make saaf-comedy-club           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Why we press the lift button twice
2. Phone at 1 percent
3. The never-ending "terms and conditions"
4. Grocery shopping without a list
5. Alarms and snooze
