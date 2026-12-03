# 80. Exam Tips Daily

Study smarter for every exam.

| | |
|---|---|
| **Channel name** | Exam Tips Daily |
| **Handle** | @ExamTipsDaily (checked free on YouTube 2026-12-03; backups: @ExamTipsDailyHQ, @ExamTipsDailyTV) |
| **Group** | Study & GK |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-exam-tips-daily` |
| **Posts** | Every day at 8:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `exam-tips-daily` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Exam Tips Daily**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Study smarter for every exam.

Proven study techniques, revision plans and exam-day tips for students.

New Short every day at 8:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
study tips, exam tips, how to study, revision, students, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #1D4ED8, white, near-black #111827

## 5. Playlists to create

- Study Methods
- Revision
- Exam Day

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-exam-tips-daily`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/exam-tips-daily.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Exam Tips Daily** in the channel list):
   ```sh
   cp ALL_Channel/080-exam-tips-daily/ytauto-channel.json config/channels/exam-tips-daily.json
   bin/ytauto channel auth exam-tips-daily --manual
   ```
3. Try it:
```sh
bin/ytauto script exam-tips-daily        # Claude writes a script: read it
bin/ytauto make exam-tips-daily           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The Pomodoro technique
2. Active recall
3. Make a revision timetable
4. What to do the night before
5. Managing exam stress
