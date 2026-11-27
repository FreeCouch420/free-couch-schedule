# Free Couch — Latest Instagram Post Gallery

This public gallery displays the **newest post from [@Freak_Ouch](https://www.instagram.com/Freak_Ouch/)**. No hashtag is required. A regular photo, all images in a carousel, or a Reel/video thumbnail can appear.

## Website
Once GitHub Pages is set to **GitHub Actions**, it publishes to:
https://freecouch420.github.io/free-couch-schedule/

## Connect Instagram
1. Authorize the Creator account @Freak_Ouch through Meta's Instagram API with Instagram Login and permission `instagram_business_basic`.
2. Go to Settings → Secrets and variables → Actions and create secret `INSTAGRAM_ACCESS_TOKEN` with the authorized token. **Never commit or share the token publicly.**
3. Open Actions → **Fetch latest Free Couch Instagram post** → Run workflow. Automatic updates also run every six hours.
4. The sync commits the current image(s) and `site/data/schedules.json`. The publishing workflow then updates GitHub Pages.

A newer unrelated Instagram post will also replace the schedule image. A failed download preserves the previously published content. Instagram tokens must be refreshed before they expire.

A normal Twitch About panel can link to the site; showing an automatically changing gallery inside Twitch itself requires a separately tested and approved Panel Extension.
