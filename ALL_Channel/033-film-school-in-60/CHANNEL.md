# 33. Film School in 60

Learn filmmaking in one minute a day.

| | |
|---|---|
| **Channel name** | Film School in 60 |
| **Handle** | @FilmSchoolIn60 (checked free on YouTube 2026-12-03; backups: @FilmSchoolIn60HQ, @FilmSchoolIn60TV) |
| **Group** | Movies & cinema |
| **Language** | English |
| **Category** | Film & Animation |
| **Google Cloud project** | `yt-film-school-in-60` |
| **Posts** | Every day at 9:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `film-school-in-60` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Film School in 60**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Learn filmmaking in one minute a day.

Shots, lighting, editing and storytelling, the basics every new filmmaker should know.

New Short every day at 9:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
filmmaking, film school, cinematography, video editing, shot types, shorts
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

- Shots
- Lighting
- Editing

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Film & Animation**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-film-school-in-60`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/film-school-in-60.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Film School in 60** in the channel list):
   ```sh
   cp ALL_Channel/033-film-school-in-60/ytauto-channel.json config/channels/film-school-in-60.json
   bin/ytauto channel auth film-school-in-60 --manual
   ```
3. Try it:
```sh
bin/ytauto script film-school-in-60        # Claude writes a script: read it
bin/ytauto make film-school-in-60           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Wide, medium and close-up shots
2. The rule of thirds
3. Three-point lighting
4. What a jump cut is
5. Why music changes a scene
