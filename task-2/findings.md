# Trial findings: SCIO today

Trial by Khang Phan on 21 Dec 2026, on a trial account, with the OptiSigns web player in Chrome on a Mac as the screen and the portal in a second window.

## Pairing (01, 02)
- The player shows a six-character code and a QR code, so a phone can pair without typing.
- An empty Screens page shows a three-step guide, and a short guided tour runs on the first visit.
- Right after pairing, the portal lets you pick or upload content without leaving the Add Screen flow.

![The player shows a pairing code and a QR code next to an empty Screens page](screenshots/01-pairing-code.webp)

![After pairing, the Select Asset window offers upload without leaving the flow](screenshots/02-paired-upload.webp)

## Assets (02, 03, 04)
- Upload takes up to 50 files at a time, up to 1 GB each, from the device, camera, Google Drive, Dropbox or OneDrive.
- New accounts start with 9 templates and apps in the library.
- A 15.5 MB video and a 10-page PDF were ready to use about a minute after upload; the PDF's record shows 5 seconds between created and updated.
- The library has search with filters, sorting, grid and list views and a preview panel. A PDF opens in a page viewer.
- Delete moves a file to Trash, not straight to deletion.

![The upload dialog with three files ready](screenshots/02-paired-upload.webp)

![The library after upload, with search, sorting, list and grid views and a preview panel](screenshots/03-library.webp)

![A PDF open in the page viewer, with its record on the right](screenshots/04-pdf-preview.webp)

## Playlists (05)
- Three panels: playlists, the open playlist, and the library to drag files from.
- Each item has a duration: images take the value set (10 s), videos their own length (29.12 s), and a PDF counts per page (10 pages x 10 s = 100 s).
- The header shows item count, total size and loop length (3 items, 19.8 MB, 2m 19s). Changes save as you go, with undo and redo, preview, and Push to Screens.
- Khang timed one full loop on the player at about 2 minutes 20 seconds (5:22:55 PM to about 5:25:15 PM), matching the 2m 19s loop length the playlist shows.

![The playlist builder with three items and their durations](screenshots/05-playlist-builder.webp)

## Schedules (06)
- Week calendar; an event plays one file or one playlist, with start and end date and time, repeat, scaling and a color.
- There is no time zone field: events are clock times, played in each screen's local time.
- The form defaulted the end to the next day, and an event that crosses midnight shows as two blocks.

![The week calendar with an event that crosses midnight, shown as two blocks](screenshots/06-schedule-calendar.webp)

## Screens (07, 08)
- A screen's content is set in Edit Screen as a file, playlist or schedule. After saving, the screen started the schedule within about a minute (seen from screenshot times, not timed with a stopwatch).
- Edit Screen warns: "Webplayer is not recommended for production use", pointing to Windows, Linux and OptiSigns Android sticks. Our plan ships a web player first to prove the slice, and a thin Android wrapper next.
- A separate "Schedule Push" sets a go-live time and an optional expiry for a single content change.
- The screen list shows Online and the assigned content.

![Edit Screen set to a schedule, with the player showing page 2 of the PDF](screenshots/07-playing.webp)

![Edit Screen with the playlist, operational schedule and advanced settings open](screenshots/08-edit-screen.webp)

## Safe delete (09)
- Deleting a file that a playlist uses opens a warning that names the playlist, says the file will be skipped there until restored, and allows restore for 30 days.
- Removing an item from a playlist gives no warning, and the playlist has undo.
- Selecting files shows bulk actions: Favorite, Add to Playlist, Set Live/Expire, Edit Tags, Move To, Move to Trash.

![The Move Asset to Trash warning that names the playlist using the file](screenshots/09-delete-warning.webp)

## Offline (10)
- With Wi-Fi off, the web player kept playing and kept looping the playlist.

![The portal in one window and the web player in another, still playing with Wi-Fi off](screenshots/10-offline.webp)

## What this means for our plan
- Safe delete in release 1 should match SCIO: name where the file is used, skip it rather than break the screen, and keep it restorable.
- Offline play and per-page PDF timing work as our plan assumes.
- Time zones stay the hardest part of schedules, since SCIO also uses local clock times per screen.
- The web player is right for proving the slice, but real shop screens need the Android wrapper, as planned for release 2.
