# SCIO slice plan: Brief A

Plan by Khang Phan. AI assisted with research, structure and review under Khang's direction; every decision and estimate is Khang's.

**Brief:** A (assets, playlists, schedules, screens).

**Why:** "I have more experience with frontend and UX/UI, so a visual product with screens and the flow between them suits me better. I'm also good at visual memory and at visualising things."

## 1. Assumptions

**Team:** three developers, each owning one part of the slice, plus a part-time QA tester. Everyone uses AI coding tools.
- Portal developer (Khang, frontend): upload, the asset library, the playlist builder, the schedule calendar, screen pages and the UX across them.
- Backend developer: the API and data model, file storage and processing, pairing codes, the rule that decides what each screen plays now, and plan limits kept as settings.
- Player developer: pairing screen, offline caching, looping with per-item durations, schedules in the screen's own time zone, online or offline reporting.
- QA tester (part-time): playback and timing checks on real screens at the end of each milestone.
- If the team halves: the backend developer also takes the player, the first release ships one player platform, and the dates move out.

**Platforms:** release 1 ships one web player that runs in a browser in full-screen kiosk mode. Release 2 wraps the same player in a thin Android app. Windows, Raspberry Pi, Tizen and webOS come later, based on customer demand.

**Release 1 (a thin path from upload to a playing screen):**
- Assets: upload images, videos and PDFs; preview; search; folders; delete with a warning when the file is in use.
- Playlists: create, add files, set order and each item's duration, loop.
- Schedules: calendar; events that play a file or playlist between a start and end time; daily or weekly repeat; default content when nothing is scheduled.
- Screens: pair by code; assign a file, playlist or schedule; online or offline status; rename; folders; offline playback of cached content.

**Release 2:** replace, duplicate, download, Live/Expire dates, nested playlists, shuffle, schedule folders and more repeat options, screen settings such as rotation and volume, remote restart, screenshots.

**Out of scope:** Operational Schedules, Split Screen, apps/templates/feeds, content tags, folder permissions and sharing.

## 2. SCIO today

Summarised from the OptiSigns help center. Each line links to its article.

**Assets**
- Uploaded files are images (JPG, PNG, BMP, GIF), video (MP4, H264 recommended) and documents (PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX). [Supported files](https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported)
- The library has search, preview, download, duplicate, replace, delete and folders. [Upload and manage files](https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets)
- Replace keeps the asset everywhere it is used, but the new file must be the same media type. [Replace an asset](https://support.optisigns.com/hc/en-us/articles/1500009498782-How-to-replace-update-an-existing-asset-image-video-documents)
- Limits depend on the plan: 1 GB per file by default and 10 GB of storage per paid screen; the Free plan has 1 GB in total and 25 MB per file. [Storage](https://support.optisigns.com/hc/en-us/articles/360016253694-Is-there-storage-limit-for-my-account), [Free plan](https://support.optisigns.com/hc/en-us/articles/33940834613139-What-Do-I-Get-With-an-OptiSigns-Free-Plan)

**Playlists**
- A playlist plays items in order on a loop. New items last 20 seconds by default and the shortest duration is 4 seconds. [Create and use playlists](https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists)
- Playlist options include scaling, shuffle, transitions and background music. [Playlist settings](https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings)
- A playlist can hold another playlist; this needs the Standard plan or above. [Nested playlists](https://support.optisigns.com/hc/en-us/articles/360043621953-How-to-Create-and-Use-Nested-Playlists)

**Schedules**
- A schedule is a calendar of events; each event plays one asset or playlist between a start and end, once or repeating. Between events the screen shows the schedule's default content, or black. [Schedules](https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns)
- Event times are clock times: each screen plays the schedule in its own local time. [Schedules](https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns)
- When events overlap, the most recently updated one plays. [Schedules](https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns)

**Screens**
- A player app shows a pairing code; the owner enters it under Screens, Add Screen. Codes are case-sensitive. [Set up a screen](https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen)
- A screen is set to an asset, a playlist or a schedule from Edit Screen, or content is pushed to it. [Assign content](https://support.optisigns.com/hc/en-us/articles/360016375153-Assign-content-to-your-screens), [Push content](https://support.optisigns.com/hc/en-us/articles/18988049363859-Push-Contents-to-your-Screens)
- Players download files, so playback continues offline; changes made meanwhile arrive on reconnect. Live content such as YouTube is skipped. [Offline](https://support.optisigns.com/hc/en-us/articles/360016376793-What-happen-if-internet-connection-is-lost)
- The portal marks a screen offline after 10 minutes without contact. [Offline status](https://support.optisigns.com/hc/en-us/articles/360016484473-Why-Does-My-Screen-Show-as-Offline-on-the-Web-Portal)

**From our trial (21 Dec 2026):** pairing, upload, playlists, schedules, safe delete and offline play all work as described above. Details and screenshots are in [findings.md](findings.md).

## 3. What we'd build

1. **Portal:** the web app (React and TypeScript) where users upload files, build playlists and schedules, and pair and manage screens.
2. **API:** accounts, assets, playlists, schedules and screens.
3. **File storage and processing:** uploads go straight from the browser to cloud storage, so large videos never pass through the API. The system then makes thumbnails for the library, converts video to MP4 (H.264), the format OptiSigns recommends and cheap Android and Fire TV devices play reliably, and turns each page of a PDF (and of Word or PowerPoint files, via PDF) into an image. The player then only ever shows images and videos, page timing is exact, and files cache well for offline play.
4. **Schedule resolver:** works out what each screen should play now and over the next 24 hours, in the screen's own time zone, and publishes that as the screen's play list.
5. **Pairing and screen registry:** a new player shows a short, expiring code; the owner types it into the portal (like linking a smart TV to YouTube); the server links the device to the account and gives the player a private key it uses from then on. Each screen has a record: name, folder, what is assigned, time zone, device details and last seen. A heartbeat about once a minute drives the online or offline status.
6. **Update delivery:** each player checks for a new play list every 30 to 60 seconds and downloads files from a CDN.
7. **Web player:** full screen in a kiosk browser; caches files for offline play; loops playlists with per-item durations; follows the schedule; sends the heartbeat.
8. **Ops:** automated tests and deploys, a staging environment, and monitoring.

The journey of one file, from upload to a screen:

```mermaid
flowchart LR
    A[Portal upload] --> B[Cloud storage]
    B --> C[Processing: thumbnails, video to MP4, document pages to images]
    C --> D[API records]
    D --> E[Schedule resolver builds the screen play list]
    E --> F[Player polls every 30-60 s]
    F --> G[CDN download]
    G --> H[Cache]
    H --> I[Plays on screen]
    I -. heartbeat .-> D
```

## 4. Build order

| Milestone | What works at the end |
|---|---|
| M0 Foundations | API and play-list formats agreed; sign-in; deploys; empty portal and player |
| M1 First file on screen | Upload a file, pair a screen, assign the file, and it plays |
| M2 Playlists | Build a playlist with order and per-item durations; it loops and keeps playing offline |
| M3 Schedules | Calendar events, including daily and weekly repeats, switch content at the right local time; default content when nothing is scheduled |
| M4 Polish and release | Search, folders, safe delete, screen pages, PDF and Office documents, testing on real screens; release 1 |

**Why this order:** M1 runs through every part with the smallest feature, so the riskiest piece, the player on a real screen, is proven by week 3 rather than at the end. Each later milestone adds one idea on top of a flow that already works. Schedules come after playlists because a schedule plays playlists.

On the chart, one day equals one week.

```mermaid
gantt
    title Release 1, in weeks (1 day on the axis = 1 week)
    dateFormat YYYY-MM-DD
    axisFormat Week %e
    section Build
    M0 Foundations (1 week)        :m0, 2000-01-01, 1d
    M1 First file on screen (2)    :m1, after m0, 2d
    M2 Playlists (2)               :m2, after m1, 2d
    M3 Schedules (3)               :m3, after m2, 3d
    M4 Polish and release (2)      :m4, after m3, 2d
    section Buffer
    Buffer, 20% (2)                :crit, buf, after m4, 2d
```

## 5. Estimates

Unit: weeks for the three-person team working in parallel. Buffer: 20%.

| Milestone | Weeks | Why |
|---|---|---|
| M0 | 1 | Setup and agreeing formats; AI speeds this up the most |
| M1 | 2 | Upload pipeline, video conversion, pairing and the player all meet for the first time |
| M2 | 2 | The playlist builder is quick; offline storage in the browser is the slow part |
| M3 | 3 | The calendar is the hardest portal screen; time zones, repeats and overlaps are easy to get wrong; the player must switch on time even offline |
| M4 | 2 | Testing on real screens always finds player bugs a laptop does not show |
| Subtotal | 10 | |
| Buffer (20%) | 2 | Mostly for the player and video processing |
| **Release 1** | **12 weeks (about 3 months)** | |

Release 2 (Android app wrapper plus the release 2 features): about 6 weeks, re-estimated after release 1 with real numbers.

**Where the time goes:** where the player meets the real world: time zones, offline play and real devices. Portal screens and API code are fast with AI, which is why the buffer is mostly for the player. Nothing is cut from release 1.

## 6. Risks and open questions

**Risks**
- The player on real devices: browser storage limits, weak TV browsers, autoplay rules.
- Time zones and daylight saving in schedules.
- Video conversion time and cost for large uploads.
- Large uploads over slow shop internet.
- Screens pick up changes within 30 to 60 seconds, not instantly.

**Open questions for OptiSigns**
- Which devices do customers use most for screens?
- What is the typical number of screens and files per account?
- Which file types matter most in practice?

## 7. Trial account

Sent to OptiSigns separately.
