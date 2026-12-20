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

**Comparison:** [KHANG: keep a one-page comparison of the same plan with 2 full-stack developers using AI?]

## 3. Platforms (how much of the screen side, which platforms)
[KHANG: how much of the screen side is built, and for which platforms?]

## 4. Depth of each part in the first release
- Assets: [KHANG]
- Playlists: [KHANG]
- Schedules: [KHANG]
- Screens: [KHANG]

## 5. What we'd build (the parts of the system)
[KHANG: what are the parts of the system?]

## 6. Order, and why
[KHANG: in what order are the parts built, and why?]

## 7. How long each part takes, and why; unit and buffer
[KHANG: estimate for each part and why; the unit; the buffer.]

## 8. Trial account email
Trial account: Khang has an OptiSigns trial account (created 19 Dec). The email is given to OptiSigns in the hand-in document only, not in this public repo.

## Not in the test
Plan tier was dropped because the test doesn't ask for it. The brief only says that upload size and storage limits depend on the plan.
