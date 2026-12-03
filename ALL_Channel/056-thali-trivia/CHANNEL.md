# 56. Thali Trivia

Fun facts about Indian food.

| | |
|---|---|
| **Channel name** | Thali Trivia |
| **Handle** | @ThaliTrivia (checked free on YouTube 2026-12-03; backups: @ThaliTriviaHQ, @ThaliTriviaTV) |
| **Group** | Cooking & food |
| **Language** | English |
| **Category** | Howto & Style |
| **Google Cloud project** | `yt-thali-trivia` |
| **Posts** | Every day at 8:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `thali-trivia` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Thali Trivia**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Fun facts about Indian food.

Where our favourite dishes came from, what spices do and surprising food facts.

New Short every day at 8:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
indian food, food facts, spices, indian cuisine, food history, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #EA580C, white, near-black #111827

## 5. Playlists to create

- Spices
- Dishes
- Sweets

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Howto & Style**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-thali-trivia`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/thali-trivia.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Thali Trivia** in the channel list):
   ```sh
   cp ALL_Channel/056-thali-trivia/ytauto-channel.json config/channels/thali-trivia.json
   bin/ytauto channel auth thali-trivia --manual
   ```
3. Try it:
```sh
bin/ytauto script thali-trivia        # Claude writes a script: read it
bin/ytauto make thali-trivia           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Where chillies came from
2. The story of the samosa
3. Why turmeric is yellow
4. How many kinds of rice
5. The history of chai in India
