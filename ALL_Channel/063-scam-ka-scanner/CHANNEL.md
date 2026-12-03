# 63. Scam Ka Scanner

Spot the scam before it spots you.

| | |
|---|---|
| **Channel name** | Scam Ka Scanner |
| **Handle** | @ScamKaScanner (checked free on YouTube 2026-12-03; backups: @ScamKaScannerHQ, @ScamKaScannerTV) |
| **Group** | Money |
| **Language** | English |
| **Category** | Education |
| **Google Cloud project** | `yt-scam-ka-scanner` |
| **Posts** | Every day at 1:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `scam-ka-scanner` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Scam Ka Scanner**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
Spot the scam before it spots you.

Common online and phone scams explained, with simple ways to stay safe.

New Short every day at 1:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
scam alert, online fraud, cyber safety, upi fraud, phishing, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #047857, white, near-black #111827

## 5. Playlists to create

- Phone Scams
- Online Scams
- Stay Safe

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Education**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-scam-ka-scanner`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/scam-ka-scanner.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Scam Ka Scanner** in the channel list):
   ```sh
   cp ALL_Channel/063-scam-ka-scanner/ytauto-channel.json config/channels/scam-ka-scanner.json
   bin/ytauto channel auth scam-ka-scanner --manual
   ```
3. Try it:
```sh
bin/ytauto script scam-ka-scanner        # Claude writes a script: read it
bin/ytauto make scam-ka-scanner           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. Fake KYC update calls
2. OTP scams
3. Fake job offers
4. QR code payment scams
5. Phishing emails
