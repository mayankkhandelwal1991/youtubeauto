# 26. Women's Cricket Facts

The stars and story of women's cricket.

| | |
|---|---|
| **Channel name** | Women's Cricket Facts |
| **Handle** | @WomensCricketFacts (checked free on YouTube 2026-12-03; backups: @WomensCricketFactsHQ, @WomensCricketFactsTV) |
| **Group** | Cricket |
| **Language** | English |
| **Category** | Sports |
| **Google Cloud project** | `yt-womens-cricket-facts` |
| **Posts** | Every day at 11:30 AM IST (Shorts, made by ytauto) |
| **ytauto name** | `womens-cricket-facts` |

## 1. Create the channel

1. Sign in to YouTube, open **youtube.com/channel_switcher**, click **Create a channel**.
2. Name: **Women's Cricket Facts**. Click **Create**.
3. YouTube Studio → **Customisation → Basic info**: set the handle and paste the description below.

## 2. Description

```
The stars and story of women's cricket.

History, records and great moments from women's cricket around the world.

New Short every day at 11:30 AM (IST).
Subscribe, and tell us in the comments what we should make next.
```

## 3. Channel keywords

YouTube Studio → Settings → Channel → Basic info → **Keywords**:

```
womens cricket, women in sport, cricket facts, cricket history, cricket records, shorts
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

- History
- Records
- Great Moments

## 6. Upload defaults

YouTube Studio → Settings → **Upload defaults**: category **Sports**, language **English**, visibility **Public**.

## 7. Connect to ytauto

1. Google Cloud: create project `yt-womens-cricket-facts`, turn on **YouTube Data API v3**, publish the OAuth consent screen
   (**In production**), create a **Desktop app** OAuth client, and save its JSON as
   `~/.config/ytauto/secrets/womens-cricket-facts.json`. Step by step: [FIRST_10.md](../FIRST_10.md).
2. Copy the config and sign in (pick **Women's Cricket Facts** in the channel list):
   ```sh
   cp ALL_Channel/026-womens-cricket-facts/ytauto-channel.json config/channels/womens-cricket-facts.json
   bin/ytauto channel auth womens-cricket-facts --manual
   ```
3. Try it:
```sh
bin/ytauto script womens-cricket-facts        # Claude writes a script: read it
bin/ytauto make womens-cricket-facts           # preview video, no upload
```

## 8. Video topics

Claude writes each script from these topics (they are in the config as `script.topics`; it picks a new one each day and avoids repeats). Needs `ANTHROPIC_API_KEY` in `.env`. Add more topics any time.

1. The first women's Test match
2. The first Women's World Cup
3. Famous women's cricket captains
4. How the women's game has grown
5. Records in women's T20
