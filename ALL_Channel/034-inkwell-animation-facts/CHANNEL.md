# 34. Inkwell Animation Facts

Fun facts about animated films.

| | |
|---|---|
| **Channel name** | Inkwell Animation Facts |
| **Handle** | @InkwellAnimationFacts (checked free on YouTube 2026-12-03; backups: @InkwellAnimationFactsHQ, @InkwellAnimationFactsTV) |
| **Group** | Movies & cinema |
| **Language** | English |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-inkwell-animation-facts` |
| **Posts** | Every day at 10:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `inkwell-animation-facts` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Inkwell Animation Facts**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Fun facts about animated films.

How animated films are made, from hand-drawn frames to computer animation.

New Short every day at 10:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
animation, animated movies, cartoon facts, how animation works, film trivia, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #B91C1C, white, near-black #111827

## 5. Playlists to create

- How It's Made
- History
- Fun Facts

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-inkwell-animation-facts`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/inkwell-animation-facts.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Inkwell Animation Facts** in the channel list):
   ```sh
   cp ALL_Channel/034-inkwell-animation-facts/ytauto-channel.json config/channels/inkwell-animation-facts.json
   bin/ytauto channel auth inkwell-animation-facts --manual
   ```
3. Try it:
```sh
bin/ytauto script inkwell-animation-facts        # Claude writes a script: read it
bin/ytauto make inkwell-animation-facts           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. How many drawings in a hand-drawn film
2. What stop-motion is
3. The first fully computer-animated feature
4. How voice actors record
5. What a storyboard is
