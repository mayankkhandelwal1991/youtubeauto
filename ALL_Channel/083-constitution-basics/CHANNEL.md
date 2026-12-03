# 83. Constitution Basics

India's Constitution, simply explained.

| | |
|---|---|
| **Channel name** | Constitution Basics |
| **Handle** | @ConstitutionBasics (checked free on YouTube 2026-12-03; backups: @ConstitutionBasicsHQ, @ConstitutionBasicsTV) |
| **Group** | Study & GK |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-constitution-basics` |
| **Posts** | Every day at 7:00 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `constitution-basics` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Constitution Basics**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
India's Constitution, simply explained.

Fundamental rights, duties and how the Indian government works, for students and citizens.

New Short every day at 7:00 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
indian constitution, polity, fundamental rights, civics, upsc, shorts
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

- Rights
- Duties
- Government

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-constitution-basics`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/constitution-basics.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Constitution Basics** in the channel list):
   ```sh
   cp ALL_Channel/083-constitution-basics/ytauto-channel.json config/channels/constitution-basics.json
   bin/ytauto channel auth constitution-basics --manual
   ```
3. Try it:
```sh
bin/ytauto script constitution-basics        # Claude writes a script: read it
bin/ytauto make constitution-basics           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. What the Preamble says
2. Fundamental rights
3. Fundamental duties
4. How a bill becomes law
5. Who the President is
