# 4. AI Chai Adda

How AI works and how to use it well, in 60 seconds.

| | |
|---|---|
| **Channel name** | AI Chai Adda |
| **Handle** | @AIChaiAdda (checked free on YouTube 2026-12-03; backups: @AIChaiAddaHQ, @AIChaiAddaTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | Science & Technology |
| **Google Cloud project** | `yt-ai-chai-adda` |
| **Posts** | Every day at 2:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `ai-chai-adda` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **AI Chai Adda**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Artificial intelligence, explained simply.

How AI chatbots and image tools work, how to write better prompts, what AI is good and bad at, and how to use it safely at work and study.

New Short every day at 2:00 PM (IST).
Subscribe to understand AI, without the hype.

What do you want to know about AI? Ask in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
ai, artificial intelligence, chatbot, prompt tips, ai tools, machine learning, how ai works, ai explained, shorts, technology
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Blue #2563EB, violet #7C3AED, white

## 5. Playlists to create

- How AI Works
- Prompt Tips
- Using AI Safely

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Science & Technology**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-ai-chai-adda`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/ai-chai-adda.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **AI Chai Adda** in the channel list):
   ```sh
   cp ALL_Channel/004-ai-chai-adda/ytauto-channel.json config/channels/ai-chai-adda.json
   bin/ytauto channel auth ai-chai-adda --manual
   ```
3. Try it:
```sh
bin/ytauto inbox ai-chai-adda        # checks the scripts in scripts/
bin/ytauto make ai-chai-adda           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
