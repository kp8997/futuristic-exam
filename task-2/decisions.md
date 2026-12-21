Plan by Khang Phan. AI assisted with research, structure and review under Khang's direction; every decision and estimate is Khang's.

# Decisions

## 1. Brief
- Brief A (assets, playlists, schedules, screens).
- Reason, in Khang's words: "I have more experience with frontend and UX/UI, so a visual product with screens and the flow between them suits me better. I'm also good at visual memory and at visualising things."

## 2. Team size and roles

**Decision:** three developers, each owning one part of the slice, plus a part-time QA tester. Everyone on the team uses AI coding tools.

| Role | Owns | Why this role |
|---|---|---|
| Portal developer (Khang, frontend) | Upload with progress; the asset library (search, preview, replace, duplicate, delete, folders); the playlist builder; the schedule calendar; screen pairing and status pages; the UX across all of them | It is most of what customers see and touch, and the largest part of the brief. It is my strongest area, so I also own the UX and the team needs no separate designer. |
| Backend developer | The API and data model for assets, playlists, schedules and screens; file storage and processing (thumbnails, video conversion); pairing codes; the rule that decides what each screen should play right now; plan limits kept as settings | Both other parts depend on its data and rules. It gives the portal an API and gives each screen a play list. |
| Player developer | The pairing screen; downloading and caching content for offline play; looping a playlist with per-item durations; following schedules in the screen's own time zone; reporting online or offline | It is the riskiest part: real devices, offline play, timing and video. It needs one owner from day one. |
| QA tester (part-time) | Playback and timing checks on real screens at the end of each milestone | Player bugs only show up on real hardware. |

**Why three people:**
- There are two hand-offs between them: the API (portal and backend) and the play list (backend and player). Once both are agreed in week one, all three work in parallel.
- It is the smallest team where every part has an owner. More people would add coordination cost that a slice this size does not need.

**What AI changes, and what it does not:** AI makes each owner faster, most on portal UI and on API and database code, least on the player, where the time goes to testing on real screens. It does not change accountability: each owner designs their part, reviews every change that goes in (AI-written code included) and answers for its quality. Owners can still cross over for small changes, for example the portal developer adding a simple endpoint that the backend developer then reviews.

**If the team halves:** the backend developer also takes the player, the first release ships one player platform, the portal and backend go first, and the dates move out.

## 3. Platforms

**Decision:** the first release ships one web player that runs in a browser in full-screen kiosk mode. The next release wraps the same player in a thin Android app.

**Why web first:** the customers in this slice are shops and kiosks in malls. Those screens are usually a PC, a mini PC or a smart TV that can run a modern browser in kiosk mode, so one web player covers most of them with one codebase. It is the fastest way to prove the full flow from upload to a playing screen, and it suits a team led by a frontend developer.

**What the web player must handle:** caching content in the browser so it keeps playing when the internet drops; muted autoplay for video, which browsers allow; starting automatically, which comes from the device's kiosk-mode setting rather than from the player; and keeping time correct for schedules.

**Known limits, and the plan for them:** browsers cap how much video can be stored offline, and some TV browsers are weak. The next release puts the same player inside a thin Android app (a WebView) for the cheap Android boxes common in signage. That adds starting on power-up and more storage without a second player codebase. Other platforms (Windows app, Raspberry Pi, Tizen, webOS) come after, based on customer demand.

## 4. Depth of each part

**Decision:** release 1 is a thin vertical slice: the full path from a file upload to that file playing on a paired screen, with each part doing only its core job. Release 2 adds improvements and the remaining features.

| Part | Release 1 | Release 2 |
|---|---|---|
| Assets | Upload images, videos and PDFs; preview; search; folders; delete, with a warning when a playlist, schedule or screen uses the file | Replace, duplicate, download, Live/Expire dates, other file settings |
| Playlists | Create; add files; set the order and each item's duration; loop | Nested playlists, shuffle, other playlist settings |
| Schedules | Calendar; events that play a file or playlist between a start and end time; daily or weekly repeat; default content when nothing is scheduled | Folders, more repeat options, other schedule settings |
| Screens | Pair by code; assign a file, playlist or schedule; online or offline status; rename; folders; offline playback of cached content | Screen settings such as rotation and volume, remote restart, screenshots |

**Why this line:** nothing in release 2 is needed for a shop's file to play on schedule. Building one thin path first proves early that the portal, backend and player work together, and brings the riskiest part, the player on a real screen, to the start rather than the end.

**Two items kept in release 1 on purpose:** offline playback, because a sign that goes black when the Wi-Fi drops fails the customer; and a safe delete, because removing a file that is in use must not break what a screen shows.

**Inside release 1:** small milestones, each ending in something that can be demoed: one file plays on a paired screen, then playlists, then schedules, then polish.

**Release 2 order:** decided by what customers ask for most after release 1.

## 5. What we'd build

1. **Portal:** the web app (React and TypeScript) where users upload files, build playlists and schedules, and pair and manage screens.
2. **API:** accounts, assets, playlists, schedules and screens.
3. **File storage and processing:** uploads go straight from the browser to cloud storage, so large videos never pass through the API. The system then makes thumbnails for the library, converts video to MP4 (H.264), the format OptiSigns recommends and cheap Android and Fire TV devices play reliably, and turns each page of a PDF (and of Word or PowerPoint files, via PDF) into an image. The player then only ever shows images and videos, page timing is exact, and files cache well for offline play.
4. **Schedule resolver:** works out what each screen should play now and over the next 24 hours, in the screen's own time zone, and publishes that as the screen's play list.
5. **Pairing and screen registry:** a new player shows a short, expiring code; the owner types it into the portal (like linking a smart TV to YouTube); the server links the device to the account and gives the player a private key it uses from then on. Each screen has a record: name, folder, what is assigned, time zone, device details and last seen. A heartbeat about once a minute drives the online or offline status.
6. **Update delivery:** each player checks for a new play list every 30 to 60 seconds and downloads files from a CDN.
7. **Web player:** full screen in a kiosk browser; caches files for offline play; loops playlists with per-item durations; follows the schedule; sends the heartbeat.
8. **Ops:** automated tests and deploys, a staging environment, and monitoring.

## 6. Order, and why
[KHANG: in what order are the parts built, and why?]

## 7. How long each part takes, and why; unit and buffer
[KHANG: estimate for each part and why; the unit; the buffer.]

## 8. Trial account email
Trial account: Khang has an OptiSigns trial account (created 19 Dec). The email is given to OptiSigns in the hand-in document only, not in this public repo.

## Not in the test
Plan tier was dropped because the test doesn't ask for it. The brief only says that upload size and storage limits depend on the plan.
