# 50. Comedy Writing Tips

How to write jokes, one tip a day.

| | |
|---|---|
| **Channel name** | Comedy Writing Tips |
| **Handle** | @ComedyWritingTips (checked free on YouTube 2026-12-03; backups: @ComedyWritingTipsHQ, @ComedyWritingTipsTV) |
| **Group** | Stand-up & comedy |
| **Language** | English |
| **Category** | Comedy |
| **Google Cloud project** | `yt-comedy-writing-tips` |
| **Posts** | Every day at 11:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `comedy-writing-tips` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Comedy Writing Tips**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
How to write jokes, one tip a day.

The craft of stand-up and joke writing: setups, punchlines, timing and stage tips.

New Short every day at 11:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
comedy writing, stand up comedy, how to write jokes, open mic, comedian tips, shorts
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

- Joke Structure
- Stage Tips
- Practice

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Comedy**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-comedy-writing-tips`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/comedy-writing-tips.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Comedy Writing Tips** in the channel list):
   ```sh
   cp ALL_Channel/050-comedy-writing-tips/ytauto-channel.json config/channels/comedy-writing-tips.json
   bin/ytauto channel auth comedy-writing-tips --manual
   ```
3. Try it:
```sh
bin/ytauto script comedy-writing-tips        # Claude writes a script: read it
bin/ytauto make comedy-writing-tips           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Setup and punchline
2. The rule of three
3. Finding jokes in daily life
4. Open mic tips
5. Handling a joke that fails
