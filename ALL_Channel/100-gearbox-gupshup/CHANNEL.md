# 100. Gearbox Gupshup

One car fact every day.

| | |
|---|---|
| **Channel name** | Gearbox Gupshup |
| **Handle** | @GearboxGupshup (checked free on YouTube 2026-12-03; backups: @GearboxGupshupHQ, @GearboxGupshupTV) |
| **Group** | Cars |
| **Language** | English |
| **Category** | Autos & Vehicles |
| **Google Cloud project** | `yt-gearbox-gupshup` |
| **Posts** | Every day at 2:30 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `gearbox-gupshup` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Gearbox Gupshup**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
One car fact every day.

How cars work, car history and tips every driver should know.

New Short every day at 2:30 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
car facts, how cars work, car tips, automobile, driving tips, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #DC2626, white, near-black #111827

## 5. Playlists to create

- How It Works
- History
- Driving Tips

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Autos & Vehicles**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-gearbox-gupshup`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/gearbox-gupshup.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Gearbox Gupshup** in the channel list):
   ```sh
   cp ALL_Channel/100-gearbox-gupshup/ytauto-channel.json config/channels/gearbox-gupshup.json
   bin/ytauto channel auth gearbox-gupshup --manual
   ```
3. Try it:
```sh
bin/ytauto script gearbox-gupshup        # Claude writes a script: read it
bin/ytauto make gearbox-gupshup           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. How an engine works
2. ABS explained
3. Why tyres have treads
4. Electric vs petrol car
5. When to change engine oil
