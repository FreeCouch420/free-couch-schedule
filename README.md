# Free Couch — Weekly Stream Schedule

Public gallery (when images have been published):
https://freecouch420.github.io/free-couch-schedule/

Twitch channel: https://www.twitch.tv/Free_Couch_/about

**Instagram is not required. No hashtags, passwords, or tokens.**

## How to update the schedule, without any Windows programs

**Open [UPLOAD SCHEDULE PICTURES](https://github.com/FreeCouch420/free-couch-schedule/tree/main/schedule-uploads).**

1. Choose **Add file → Upload files** while inside `schedule-uploads`.
2. Drag all this week's pictures from the PC to GitHub **together**.
3. Choose **Commit changes**.
4. GitHub automatically publishes the *newest group of pictures* to the site. Previous uploaded images stay archived.

Use filenames such as `2026-11-27_01.png`, `2026-11-27_02.png` for a set, with different names each week. No need to delete old weeks. Supported PNG, JPEG, WebP, GIF, up to 12 pictures and 25 MiB each.

You can also **send the images in the ChatGPT conversation** and ask to publish; ChatGPT has access to the connected GitHub account. (It cannot read files directly from your Windows PC unless you attach them.)

### Existing Windows folder sync still works

The optional old Windows uploader can continue updating `site/media` and `site/data/schedules.json`. The website honors the most recently updated source (the PC manifest or newest browser upload). You do not need to reinstall it or use it for the GitHub upload approach.

### Where it displays on Twitch

A Twitch About panel can link to the live gallery but cannot contain its rotating pictures directly. To show the changing gallery *inside Twitch*, a panel extension is required. We have not installed a panel extension on the Twitch account.

The website publishes via [GitHub Actions](https://github.com/FreeCouch420/free-couch-schedule/actions/workflows/deploy-pages.yml) and retains Free Couch's original artwork unmodified.
