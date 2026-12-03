# 22. Howzat Quiz

Test your cricket knowledge every day.

| | |
|---|---|
| **Channel name** | Howzat Quiz |
| **Handle** | @HowzatQuiz (checked free on YouTube 2026-12-03; backups: @HowzatQuizHQ, @HowzatQuizTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-howzat-quiz` |
| **Posts** | Every day at 10:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `howzat-quiz` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Howzat Quiz**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Test your cricket knowledge every day.

Quick cricket quizzes with the answer at the end. Play along and share your score.

New Short every day at 10:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
cricket quiz, cricket trivia, quiz, cricket questions, sports quiz, shorts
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

- Easy Quiz
- Hard Quiz
- Records Quiz

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-howzat-quiz`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/howzat-quiz.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Howzat Quiz** in the channel list):
   ```sh
   cp ALL_Channel/022-howzat-quiz/ytauto-channel.json config/channels/howzat-quiz.json
   bin/ytauto channel auth howzat-quiz --manual
   ```
3. Try it:
```sh
bin/ytauto script howzat-quiz        # Claude writes a script: read it
bin/ytauto make howzat-quiz           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Guess the format
2. Which country won the first World Cup
3. How many players in a team
4. Name the fielding position
5. What does a duck mean
