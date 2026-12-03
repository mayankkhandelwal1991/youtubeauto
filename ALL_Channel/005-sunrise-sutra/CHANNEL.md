# 5. Sunrise Sutra

Start your day with one useful idea.

| | |
|---|---|
| **Channel name** | Sunrise Sutra |
| **Handle** | @SunriseSutra (checked free on YouTube 2026-12-03; backups: @SunriseSutraHQ, @SunriseSutraTV) |
| **Group** | Facts, science & learning |
| **Language** | English |
| **Category** | People & Blogs |
| **Google Cloud project** | `yt-sunrise-sutra` |
| **Posts** | Every day at 6:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `sunrise-sutra` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Sunrise Sutra**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One useful idea to start your morning.

Habits, focus, discipline and calm, explained in under a minute so you can use them the same day.

New Short every morning at 6:30 AM (IST).
Subscribe and build a better day, one morning at a time.

What are you working on this year? Share it in the comments.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
motivation, morning motivation, habits, self improvement, discipline, productivity, mindset, focus, success, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: Orange #F97316, cream #FFF7ED, charcoal #1C1917

## 5. Playlists to create

- Habits
- Focus
- Discipline
- Morning Routine

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **People & Blogs**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-sunrise-sutra`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/sunrise-sutra.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Sunrise Sutra** in the channel list):
   ```sh
   cp ALL_Channel/005-sunrise-sutra/ytauto-channel.json config/channels/sunrise-sutra.json
   bin/ytauto channel auth sunrise-sutra --manual
   ```
3. Try it:
```sh
bin/ytauto inbox sunrise-sutra        # checks the scripts in scripts/
bin/ytauto make sunrise-sutra           # preview video, no upload
```

## 8. First videos

Ready-to-post scripts are in [scripts/](scripts/), used in name order. Add more (`004-….txt` …) in the same format; a posted script moves to `scripts/used/`. When they run out, the channel waits. To let Claude write them instead, set `"provider": "claude"`.
