# Launching channels 1–10

Everything on the server is ready. The steps left need you in a browser, because only you can create
channels and sign in to Google.

| # | Channel | Handle | Posts daily (IST) | ytauto name |
|---|---|---|---|---|
| 1 | Fact Phuljhadi | @FactPhuljhadi | 8:00 AM | `fact-phuljhadi` |
| 2 | Cosmo Kettle | @CosmoKettle | 10:00 AM | `cosmo-kettle` |
| 3 | Plain Pixel Tech | @PlainPixelTech | 12:00 PM | `plain-pixel-tech` |
| 4 | AI Chai Adda | @AIChaiAdda | 2:00 PM | `ai-chai-adda` |
| 5 | Sunrise Sutra | @SunriseSutra | 6:30 AM | `sunrise-sutra` |
| 6 | Chronicle Chai | @ChronicleChai | 4:00 PM | `chronicle-chai` |
| 7 | Pebble Pals Learning (made for kids) | @PebblePalsLearning | 5:00 PM | `pebble-pals-learning` |
| 8 | Jungle Jharokha | @JungleJharokha | 6:00 PM | `jungle-jharokha` |
| 9 | Sochne Wali Science | @SochneWaliScience | 8:00 PM | `sochne-wali-science` |
| 10 | Riddle Rickshaw | @RiddleRickshaw | 9:00 PM | `riddle-rickshaw` |

## Already done on the server

- **Configs installed** in `config/channels/`. `bin/ytauto channel list` shows all 10.
- **7 scripts per channel** (one week) in each `ALL_Channel/<folder>/scripts/`. Check them with `bin/ytauto inbox <name>`.
- **Voice:** gTTS with an Indian-English accent. **Captions:** every slide shows the spoken line under the headline.
- **Preview video per channel**, rendered with ffmpeg here and not uploaded. `bin/ytauto make <name>` prints where it is.
- **Secrets folder** outside the web root: `~/.config/ytauto/secrets/` (set in `.env`).
- **Logo, banner and watermark** in each `ALL_Channel/<folder>/branding/`.

## Your steps, per channel (about 15 minutes each)

1. **Create the channel.** Go to youtube.com/channel_switcher → *Create a channel*, using the name from the table.
   Then in YouTube Studio → Customisation:
   - set the handle;
   - paste the description from that channel's `CHANNEL.md`;
   - upload `logo.png`, `banner.png` and `watermark.png` from its `branding/` folder.

   For **Pebble Pals Learning**, also go to Settings → Channel → Advanced and set *made for kids*.
2. **Google Cloud project for this channel** (steps in the section below). Save its Desktop-app JSON as
   `~/.config/ytauto/secrets/<ytauto name>.json`, e.g. `fact-phuljhadi.json`.
3. **Sign in:** `bin/ytauto channel auth <ytauto name> --start` prints a link.
   - Open it, choose your account, then **the channel with this name**, and click Allow.
   - The next page won't load. That's expected: copy its address from the browser bar.
   - Run `bin/ytauto channel auth <ytauto name> --finish "<address>"`, or send the address to Claude.
   - It prints which YouTube channel it signed in to. Check it's the right one.
4. **First post:** `bin/ytauto post <ytauto name>` uploads one video now. Check it on YouTube.

When `bin/ytauto doctor` shows no `FIX` lines for a channel, it's ready.

## The Google Cloud project (one per channel)

Each channel has its own project, so each gets its own upload quota (10,000 units a day, about 6 uploads).
Google may limit how many projects one account can create. If it refuses a new one, use *Request increase*
on that message.

1. console.cloud.google.com → project menu at the top → **New project** → name `yt-<ytauto name>`
   (e.g. `yt-fact-phuljhadi`) → Create, then select it.
2. **APIs & Services → Library** → search **YouTube Data API v3** → **Enable**.
3. **OAuth consent screen** (Google Auth Platform):
   - Get started → app name (e.g. `Fact Phuljhadi uploader`), your email as support email → Audience **External** → your email as contact → Create.
   - **Audience → Publish app** → Confirm. It now says *In production*. If it stays in *Testing*, sign-ins expire after 7 days.
4. **Clients** (or Credentials) → **Create client** → type **Desktop app** → Create → **Download JSON**.
5. Put the file on the server as `~/.config/ytauto/secrets/<ytauto name>.json`.

When you sign in, Google warns that the app isn't verified. That's normal for your own app: click
**Advanced → Go to … (unsafe)**. The app is yours, and it can only reach the channel you pick.

## Turn on daily posting (once, after the channels are signed in)

```sh
crontab -e
# add this line:
*/10 * * * * /var/www/html/mayank/MK/YouTubeAuto/bin/ytauto run-due >/dev/null
```

Every 10 minutes this posts any channel whose time has come. A channel that isn't signed in is skipped
with an error in `data/logs/ytauto.log`. So turn cron on only when the channels are signed in, or set
`"enabled": false` in the config of any channel that isn't ready yet.

## After the first week

Each posted script moves to `scripts/used/`. When a channel's inbox is empty it waits; it doesn't fail.
Before then, do one of these:

- add more script files (`008-….txt`, …) in the same format; or
- set `"provider": "claude"` in its `config/channels/<name>.json`, so Claude writes them. This needs
  `ANTHROPIC_API_KEY` in `.env`; read a few with `bin/ytauto script <name>` before you trust it.
