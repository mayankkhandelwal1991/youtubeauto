# 77. Cartridge Kahaniyan

The classic era of video games.

| | |
|---|---|
| **Channel name** | Cartridge Kahaniyan |
| **Handle** | @CartridgeKahaniyan (checked free on YouTube 2026-12-03; backups: @CartridgeKahaniyanHQ, @CartridgeKahaniyanTV) |
| **Group** | Gaming |
| **Language** | English |
| **Category** | Gaming |
| **Google Cloud project** | `yt-cartridge-kahaniyan` |
| **Posts** | Every day at 4:00 PM IST (Shorts, made by ytauto) |
| **ytauto name** | `cartridge-kahaniyan` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Cartridge Kahaniyan**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The classic era of video games.

Arcades, cartridges and the games that started it all.

New Short every day at 4:00 PM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
retro gaming, gaming history, arcade, classic games, consoles, shorts
```

## 4. Branding

Ready-made images are in [branding/](branding/):

| File | Where to upload it |
|---|---|
| `branding/logo.png` (800×800) | YouTube Studio → Customisation → Branding → **Picture** |
| `branding/banner.png` (2560×1440) | Customisation → Branding → **Banner image** (text sits inside the safe area, so it shows on TV, desktop and phone) |
| `branding/watermark.png` (150×150) | Customisation → Branding → **Video watermark** |

Colours: #7C3AED, white, near-black #111827

## 5. Playlists to create

- Arcades
- Cartridges
- Handhelds

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Gaming**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-cartridge-kahaniyan`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/cartridge-kahaniyan.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Cartridge Kahaniyan** in the channel list):
   ```sh
   cp ALL_Channel/077-cartridge-kahaniyan/ytauto-channel.json config/channels/cartridge-kahaniyan.json
   bin/ytauto channel auth cartridge-kahaniyan --manual
   ```
3. Try it:
```sh
bin/ytauto script cartridge-kahaniyan        # Claude writes a script: read it
bin/ytauto make cartridge-kahaniyan           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The golden age of arcades
2. Why cartridges were used
3. The first handheld consoles
4. 8-bit explained
5. How video game music was made
