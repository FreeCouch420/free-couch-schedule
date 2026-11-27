# Free Couch Schedule — Local Windows Folder Sync

This gallery now uses **schedule images from your own Windows PC**, not Instagram. It is designed to be the destination of the "Weekly Schedule" panel on [Free_Couch_ on Twitch](https://www.twitch.tv/Free_Couch_/about).

**Public gallery (after enabling GitHub Pages):**
https://freecouch420.github.io/free-couch-schedule/

## Weekly routine

1. Put your own schedule pictures in `Documents\Free Couch Schedule Images` on your Windows PC.
2. Remove last week's images from the folder.
3. Keep `Start_Free_Couch_Schedule_Sync.bat` running until it says `PUBLISHED`. You can close it afterward.
4. The GitHub Pages site updates after the Pages deployment completes. The Twitch panel URL never needs to change.

Filenames control order: `01.png`, `02.png`, etc. Up to twelve images per week. Art is uploaded unchanged.

## First-time setup
Get the **Free Couch PC Folder to Twitch Schedule Gallery** kit from the chat, extract its ZIP, install [GitHub CLI](https://cli.github.com/), and authenticate via `gh auth login` as **FreeCouch420**. No password or token is stored in the script.

Enable Pages in [repository Settings → Pages](https://github.com/FreeCouch420/free-couch-schedule/settings/pages), Source = **GitHub Actions**.

The gallery reads `site/data/schedules.json`, which is updated by the Windows sync utility. The sync only runs while the utility is open, but the last published images stay available online.

## Twitch placement
A regular Twitch About panel cannot execute a live gallery. Make one static "Weekly Schedule" panel and link it to the URL above. To display the changing pictures *within* Twitch, you'd need a Twitch Panel Extension, not a regular panel. To show pictures *on the stream video*, a Streamlabs Browser Source can use a local HTML slideshow directly.
