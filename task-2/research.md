# Research: how Brief A's features work in SCIO today

Scope of this file: what the OptiSigns help center says the portal does today for Assets, Playlists, Schedules and Screens (Brief A). It does not say how to build anything. Every fact line ends with the URL of the article it comes from. Anything the articles do not settle is listed at the end under "Things Khang should check in the trial".

Source: the help center articles in `task-1/articles/` (read only). Where two articles disagree, both lines are given and the clash is listed in the trial checklist.

Plan names used by the articles: Free Plan, Free Trial (gives Pro Plus features), Standard, Pro, Pro Plus. The articles name Standard, Pro Plus and "Pro+" as thresholds for some features; they do not list every plan side by side (pricing page is linked but is not an article here).

---

## 1. Assets (uploaded files only: images, videos, documents)

### What an asset is, where it lives
- The **Files/Assets** page is where you upload, search, preview, download, delete, add to playlists, replace thumbnails, duplicate and replace assets. https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets
- Assets can also be apps, templates and feeds; this file covers only directly uploaded images, videos and documents. "Replace Asset" is only offered on directly uploaded assets, not on created apps. https://support.optisigns.com/hc/en-us/articles/1500009498782-How-to-replace-update-an-existing-asset-image-video-documents

### Upload
- Upload by clicking **Upload Files**, then dragging files in or importing from Google Drive, Dropbox, OneDrive and others, then clicking **Upload**. A success message and the files then appear. https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets
- Other import sources named in the getting-started guide: My Device, Camera, Google Drive, Dropbox, OneDrive. https://support.optisigns.com/hc/en-us/articles/18823504383891-OptiSigns-Getting-Started-Guide
- Up to 50 files at a time, up to 1 GB each. https://support.optisigns.com/hc/en-us/articles/18823504383891-OptiSigns-Getting-Started-Guide

### Supported types
- Images: JPG, PNG, BMP, GIF. https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported
- Video: MP4, recommended H264. "Additional video codecs may be supported depending on your hardware"; users are advised to convert to MP4 before upload. https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported
- Documents: PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX, all OpenOffice file types. https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported
- The getting-started guide also lists "audio" among supported uploads, and the playlist settings article says background music needs an MP3 uploaded first. The supported-types article does not list audio. https://support.optisigns.com/hc/en-us/articles/18823504383891-OptiSigns-Getting-Started-Guide and https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings
- If a device cannot decode a video, it shows an error message instead of the video; a slow or frame-dropping video means software decoding or too high a resolution/bit rate. Fire TV, Android and Roku rely on hardware decoding and are most likely to fail. https://support.optisigns.com/hc/en-us/articles/360038992973-Video-Codec-or-Video-Playback-Issues-and-How-to-Re-encode-Videos
- PDFs from Google Docs/Slides, Microsoft Office or Adobe play fine; very large PDFs can have issues. https://support.optisigns.com/hc/en-us/articles/360024310813-How-to-use-a-PDF-with-OptiSigns
- PDF/document timing: as a direct screen asset or playlist item, the duration set is for the whole document and is divided across pages (200 s over 10 pages = 20 s per page). Minimum is 4 s per page. https://support.optisigns.com/hc/en-us/articles/360024310813-How-to-use-a-PDF-with-OptiSigns and https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do

### Size and storage limits (plan-based)
- Per-file upload limit: 1 GB by default; can be lifted by contacting support. https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported
- Paid accounts: 10 GB of cloud storage per paid screen (5 paid screens = 50 GB); more on request by email. https://support.optisigns.com/hc/en-us/articles/360016253694-Is-there-storage-limit-for-my-account
- Free Plan: 1 GB cloud storage, files of up to 25 MB each, up to 3 screens, 3 users. https://support.optisigns.com/hc/en-us/articles/33940834613139-What-Do-I-Get-With-an-OptiSigns-Free-Plan
- Free Trial (14 days, all Pro Plus features): 2 screens, 1 GB cloud storage. https://support.optisigns.com/hc/en-us/articles/37966066335891-Getting-Started-with-an-OptiSigns-Free-Trial
- Playlist content is capped at 2 GB, which device storage can lower further. https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported
- Files in Trash still count toward storage until deleted forever. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- Thumbnails: GIF, PNG, JPG, WEBP, SVG or MP4, max 500 KB. https://support.optisigns.com/hc/en-us/articles/18399492388371-How-to-Customize-the-Thumbnail-of-Files-Assets-and-Folders

### Search
- Search box searches as you type for files containing the typed phrase. https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets
- A sidebar in Files/Assets lists tags (for example the automatic **[Live & Expire]** tag; clicking it shows all such assets). https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time

### Preview and download
- Hover a file and click the blue download button; a new window opens with the file, which you can preview or save. https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets
- The account setting "Disable ability for user to download content from management portal" (Preferences page) removes the download button for users. https://support.optisigns.com/hc/en-us/articles/360020931734-Can-I-Disable-the-Download-Button-for-Assets
- Opening an asset: a personal setting "Single click to select assets" makes single click select and double click open. https://support.optisigns.com/hc/en-us/articles/1500006056101-Multi-select-assets-in-Files-Assets-view

### Duplicate
- Three-dot menu, **Duplicate Asset**; the copy is named "copy of ..." plus the original file name. https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets

### Replace
- Three-dot menu, **Replace Asset**; the replacement must be the same media type as the original (image for image, video for video). https://support.optisigns.com/hc/en-us/articles/1500009498782-How-to-replace-update-an-existing-asset-image-video-documents
- The new file takes the old one's place everywhere the asset is used (playlist, schedule, ScreenZones, etc.). Upload time depends on file size. https://support.optisigns.com/hc/en-us/articles/1500009498782-How-to-replace-update-an-existing-asset-image-video-documents
- "Show Playlists Using This" in the asset menu lists the playlists that use the asset, each linking to its playlist editor. https://support.optisigns.com/hc/en-us/articles/4472060158355-How-to-get-the-list-of-playlists-where-the-asset-is-used

### Delete and Trash
- Delete from the three-dot menu; newer wording is **Move to Trash**. https://support.optisigns.com/hc/en-us/articles/360025661053-How-Can-I-Remove-Delete-Uploaded-Files-or-Assets (older wording "Delete": https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets)
- Trash keeps items 30 days, then deletes them permanently. Files/Assets, Engage, Playlists and Schedules each have their own Trash; Screens do not go to Trash. Trash is on every plan including Free. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- While an asset is in Trash: content assigned directly to a screen is replaced by the screen's default content; inside a playlist, schedule or split screen it is skipped and the rest keeps playing; on restore it returns to the same place. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- Restore goes to the original folder, or to the top level (Root) if that folder is gone; a restored folder whose name already exists gets "(restored)" added. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- Owner and Super Admin see all Trash items; other roles see only items they deleted. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- Content deleted through the API or the classic portal skips Trash and is deleted permanently at once. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- On the Free Plan, restoring a file into a playlist that would then exceed the limit is refused with "Playlist is full"; options are "Restore asset only" or upgrade. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content

### Multi-select and bulk actions
- Select several assets by the hover tick box, by Shift-click between two tick boxes, or by the single-click preference. Toolbar actions: Delete, Move, Edit Tags, Set Live/Expire. https://support.optisigns.com/hc/en-us/articles/1500006056101-Multi-select-assets-in-Files-Assets-view
- Select one or many assets and **Add to Playlist(s)**; assets are added to the end of each chosen playlist. https://support.optisigns.com/hc/en-us/articles/4404616139411-Add-1-or-multiple-assets-to-many-playlists-at-the-same-time

### Folders
- Folders exist for Files/Assets, Playlists and Schedules via a **New Folder** button on each page; folders can be given a custom thumbnail. https://support.optisigns.com/hc/en-us/articles/360043670633-Organizing-your-files-assets-playlists-and-schedules-by-using-Folders and https://support.optisigns.com/hc/en-us/articles/18399492388371-How-to-Customize-the-Thumbnail-of-Files-Assets-and-Folders
- Moving a folder to Trash moves everything inside it and needs an extra confirmation tick. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content
- Folder permissions (Pro Plus or higher): set at creation (**Advanced**) or later (three dots, **Change Permissions**); Owners/Admins see all folders, only Users are restricted; permissions cannot be set per asset. A child folder created after the parent inherits its permissions; changing the parent later does not update existing children. Edit without View lets a user upload but not see contents. https://support.optisigns.com/hc/en-us/articles/360044600474-Folder-Level-Permissions
- Folders can be shared across teams/users, including external users. https://support.optisigns.com/hc/en-us/articles/360044600474-Folder-Level-Permissions and https://support.optisigns.com/hc/en-us/articles/18986181635859-How-to-Share-Contents-with-Other-Users-Teams

### File settings
- **Live/Expire** (Standard plan or above): three-dot menu, **Set Asset to Live/Expire**, or bulk **Set Live/Expire**. Type is **One time** (Live Immediately or Live At; Non Expiring or Expire At; Time Zone; optional "Automatically delete this asset after it expired") or **Schedule** (asset is live only during a chosen schedule's slots; Time Zone). https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time
- Outside its live window a screen skips the asset and moves to the next item, whether pushed directly or via playlist/schedule. Expire time must be after live time and at least one must be set. https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time
- Badges on the card: Live in…, Expire in… (only within 7 days of expiry), Live since…, Expired…. Playlists and schedules show a banner counting expired items, with a list and **Delete All**. A schedule-type setting with no upcoming slots shows as Expired. **Reset** removes the settings. https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time
- Tags: assets can be tagged (Edit Tags); tag details are in https://support.optisigns.com/hc/en-us/articles/38062664690195-Tagging-in-OptiSigns
- Replace thumbnail on any asset or folder (see limits above). https://support.optisigns.com/hc/en-us/articles/18399492388371-How-to-Customize-the-Thumbnail-of-Files-Assets-and-Folders

---

## 2. Playlists

### What a playlist is
- A playlist plays images, videos, apps, templates and feeds one after another, in the order chosen, on a continuous loop. Changes made later reach every screen playing it. Items can also be other playlists (nested). https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Created from **Playlists**, **Create Playlist**, name required. Only possible from **Home**, not from Shared, Favorites or Trash. The editor header shows item count, total file size and total play time. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists

### Items and durations
- Add by dragging from the asset panel, clicking "Drag items here or click to browse assets", or **Add Selected Items to Playlist**. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists and https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings
- Reorder by dragging, or right-click **Move to top** / **Move to bottom**. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Default item duration is 20 seconds unless a different default is set; shortest duration is 4 seconds; documents need at least 4 seconds per page. A reset button appears on a video whose length was changed. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Bulk **Edit Duration** or **Remove** for several ticked items. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Some content sets its own timing and its duration cannot be edited: MRSS feeds, content from Google Drive, Dropbox and OneDrive, Content Rotation apps. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Per-item **Asset Options**: Transition, "Adv. playback settings apply to" (All / Play on / Not play on, by screens or screen tags), Target tags, Item Schedule, Play Every, Mute (for content with audio). https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- "Apply To" (play on / not play on screens) needs "Pro+" plan per one article; **Item Schedule** lets an item play only at set times and days, with custom occurrences. https://support.optisigns.com/hc/en-us/articles/20062273670163-How-to-Control-and-Schedule-Playlist-Items
- **Play Every** (e.g. once per hour): waits for the current item to finish, then plays; only works on a root-level playlist (not inside a sub-playlist); the item's position in the list then does not matter. Pro Plus or higher. https://support.optisigns.com/hc/en-us/articles/22474034993043-Advanced-Playlist-Item-Playback-Control-Campaign-Management
- Assets that are expired or not yet live are skipped and counted in the "expired items" banner. https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time

### Looping and playback
- The playlist loops continuously. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- **Shuffle** randomises playback order. **Resume on next play** continues from where the playlist left off, even partway through a video (Pro Plus or higher). **Playlist - Max Duration** sets a maximum playback length (minimum 4 seconds). https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings and https://support.optisigns.com/hc/en-us/articles/22474034993043-Advanced-Playlist-Item-Playback-Control-Campaign-Management
- Viewers can pause/next/previous a playlist when the screen's **Playback Control** is activated (timeout, autoplay video, nav bar options). https://support.optisigns.com/hc/en-us/articles/4416704273811-Manually-control-playlist-playback-with-OptiSigns

### Nested playlists
- Add with **Add Playlist**; available on Standard plan and above; the Free plan cannot nest. https://support.optisigns.com/hc/en-us/articles/360043621953-How-to-Create-and-Use-Nested-Playlists and https://support.optisigns.com/hc/en-us/articles/33940834613139-What-Do-I-Get-With-an-OptiSigns-Free-Plan
- A child playlist item can have a limit duration in the parent: shorter child repeats until the limit; longer child is cut off at the limit. Transitions set inside the child stay. https://support.optisigns.com/hc/en-us/articles/360043621953-How-to-Create-and-Use-Nested-Playlists
- **Sub-playlist control** (Pro Plus or higher): "Rotate X items" per round and "Max duration per item"; ignored when Sync Play is on in the master playlist. https://support.optisigns.com/hc/en-us/articles/22474034993043-Advanced-Playlist-Item-Playback-Control-Campaign-Management

### Playlist settings
- **Playlist Options** (More actions menu or gear icon): Scale Image / Scale Video / Scale Document (None, Fit, Stretch, Zoom; default Fit), Shuffle, Default Transition (Fade, Slide from Right, Slide from Left, Rotate In, Flip, Gallery, None), Transition Speed (Slow, Medium, Fast, Custom), Background Music (needs an uploaded MP3). https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings
- **Advanced** options: Max Duration, Adv. playback settings apply to, Target Screens (by name or tag), Target tags, Sub-playlist Schedule, Sub-playlist control, Resume on next play, Respect Orientation (None, Both, Landscape, Portrait). https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings
- Several playlists can be selected and their options changed at once. A playlist can be given a colour, which shows in schedules. https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings
- **Default Playlist Settings** (account-wide): default item duration, default scale for image/video/document, default transition, default target tags. Only the account owner or a super admin can change them. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Content tags: tag assets or a whole playlist; a screen's **Content Tag Rule** then decides which tagged items play on it (Pro Plus or above). https://support.optisigns.com/hc/en-us/articles/20879903340947-How-to-Use-Content-Tags-in-the-Playlist
- Autosave a few seconds after each change ("Changes Saved"); a failed save shows **Error** with **Retry** and is retried automatically. Undo / Redo (Ctrl+Z / Ctrl+Y) and **Preview** at the top. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- More actions menu: Playlist Options, Move Playlist (to folder), Duplicate Playlist, Share Link, Playlist Operation Report, Used In (screens, schedules, split screens that use it), Move to Trash (restorable for 30 days). https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- External sharing by link and folder sharing. https://support.optisigns.com/hc/en-us/articles/21708242980755-Sharing-Playlists-and-Folders-with-External-Users

### Limits and warnings
- Free plan: 30 items and 200 MB per playlist; no nested playlists. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Paid: playlist total capped at 2 GB, device storage may lower it; editor warns above 2 GB. https://support.optisigns.com/hc/en-us/articles/360016342373-What-types-of-files-are-supported and https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Warning bar cases: items need a higher plan, expired items, Background Music with streaming content, file size above 2 GB. https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Users who lack access to some folders see only the items they can access, but Total Time still counts hidden items; a warning shows. https://support.optisigns.com/hc/en-us/articles/360044600474-Folder-Level-Permissions

### Folders
- **New Folder** button on the Playlists page; same folder permission rules as assets (above). https://support.optisigns.com/hc/en-us/articles/360043670633-Organizing-your-files-assets-playlists-and-schedules-by-using-Folders and https://support.optisigns.com/hc/en-us/articles/360044600474-Folder-Level-Permissions

---

## 3. Schedules

### What a schedule is
- A schedule is a calendar of **events**. Each event plays one asset or one playlist from a start time to an end time, once or repeating. A screen set to a schedule plays whichever event is active; when none is active it plays the schedule's default content, or goes black if none is set. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Plan: Standard or above. On the Free plan you can explore but cannot put a schedule on a screen. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns and https://support.optisigns.com/hc/en-us/articles/33940834613139-What-Do-I-Get-With-an-OptiSigns-Free-Plan
- Create from **Schedules**, **Create Schedule**, name, **Create**. Only from **Home**, not Shared/Favorites/Trash; needs permission to edit schedules. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns

### Events
- Add with **Add Event** or by dragging across the calendar (start and end prefilled). Fields: asset or playlist, Start, End, Repeat, Scale (for an asset: None, Fit, Stretch, Zoom), Event Color (calendar only, does not affect screens). Save is disabled until an asset or playlist is chosen; "End time must be after start time" is enforced. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Click an event to edit or delete; drag to move, drag an edge to resize. Views: Month, Week, Day, plus Today and arrows. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns

### Recurrence
- Repeat options: Does not repeat, Daily, Weekly on a day, Monthly on the first/other weekday of the month or on a date, Monthly on end of month, Every weekday (Mon–Fri), Every Weekend, Custom. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Custom recurrence: Repeat Daily/Weekly/Monthly/Yearly, Every N units, Ends Never / On a date / After N occurrences, with a text Preview. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Editing or deleting a repeating event asks whether it applies to "This event only" or "All events" in the series. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns

### Time zones
- Event times are clock times, not tied to the scheduler's computer. Each screen plays the schedule in its own local time (10–11 AM plays at 10–11 AM Eastern in New York and Pacific in Los Angeles), so one schedule serves screens in several zones. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- A device's time zone can be changed from the portal with a remote command (globe button). https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Live/Expire has its own Time Zone field, separate from schedule events. https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time

### Overlaps
- Saving an overlapping event shows an **Event Overlap** warning listing the colliding events with **Adjust Times** or **Save Anyway**. If kept, the most recently updated event plays during the overlap. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns

### Default content (between events)
- Per schedule (**More actions**, **Schedule options**): None, Use Account Default, Asset, Playlist. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Account-wide (**Global default settings**, wrench icon): None, Asset, Playlist. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- One older article says the account default applies to **newly created** schedules only, and that the schedule-level setting wins; another says schedules set to Use Account Default play it. https://support.optisigns.com/hc/en-us/articles/360040943374-Assign-Default-Content-for-Schedules and https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- No default content means a black screen between events. https://support.optisigns.com/hc/en-us/articles/360040943374-Assign-Default-Content-for-Schedules

### Folders and management
- **New Folder** on the Schedules page; **Move to folder**, **Duplicate schedule**, **Move to Trash** (30 days) from More actions; bulk Move to / Move to Trash from the list. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Folder permission nuance: users without access see a greyed "Non-accessible item" on the schedule, plus a warning. https://support.optisigns.com/hc/en-us/articles/360044600474-Folder-Level-Permissions
- Expired items in a schedule show a banner with the date of the event using them. https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time

### Assigning a schedule
- From the schedule: **Push To Screens**, pick screens, **Push Now**, **Push**. From a screen: **Edit**, Content Type **Schedule**, Selected Schedule, **Save**. The screen plays the schedule until given something else. https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns
- Schedules decide content; turning screens on/off, volume and input on a timetable is a separate feature, **Operational Schedules** (HDMI-CEC, RS-232). https://support.optisigns.com/hc/en-us/articles/360016981853-Creating-and-Using-Schedules-with-OptiSigns

---

## 4. Screens

### Pairing by code in the player app
- Install the OptiSigns app on the player (Android, Fire TV, Windows, Mac, Linux) and open it; it asks whether to auto-start and then shows a pairing code. https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen
- In the portal: **Screens**, **Add Screen**, type the code into **Pair code**, **Pair**; the player then shows **Paired**. https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen and https://support.optisigns.com/hc/en-us/articles/18823504383891-OptiSigns-Getting-Started-Guide
- Codes are case-sensitive; a **Use lowercase pairing code** checkbox exists for players that show lowercase. Error text: "Please verify the code and try again. Codes are case-sensitive." https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen
- **Add Screen** is greyed out when the plan's screen limit is reached or the role cannot add screens. https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen
- Free plan allows 3 screens and only certain device types (OptiSigns Android Player, Pro/ProMax, OptiKiosk, Windows, Linux, Raspberry Pi, macOS); other device types show "Free Plan does not support". https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen and https://support.optisigns.com/hc/en-us/articles/33940834613139-What-Do-I-Get-With-an-OptiSigns-Free-Plan
- Unpair from the portal (three-dot menu, **Remove**, type DELETE, cannot be undone) or from the device (side menu, **Unpair Device**). https://support.optisigns.com/hc/en-us/articles/360016374813-Set-Up-Add-or-Unpair-a-Screen
- Screens do not go to Trash. https://support.optisigns.com/hc/en-us/articles/58353855836307-How-to-Use-Trash-to-Restore-Deleted-Content

### Assigning files, playlists or schedules
- **Edit** a screen, choose **Content Type**: Asset, Playlist, Schedule or Stop Playing; then pick the Selected Asset/Playlist/Schedule; **Save**. https://support.optisigns.com/hc/en-us/articles/360016375153-Assign-content-to-your-screens and https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Several screens can be selected and edited as a group with the same Content Type choices. https://support.optisigns.com/hc/en-us/articles/18988049363859-Push-Contents-to-your-Screens
- Second route, **Push to Screens**, from Files/Assets, Playlists, Schedules, Split Screen and Designer. Timing options: Push (now), Schedule Changes (go-live time, optional expiry that stops or reverts to the last played content), Temp Takeover (set period, then reverts). Targets: screens, tags, tag rules. https://support.optisigns.com/hc/en-us/articles/18988049363859-Push-Contents-to-your-Screens and https://support.optisigns.com/hc/en-us/articles/28295104605843-How-to-Create-Use-Playlists
- Pushing an asset to a screen already running a playlist offers: add it to the end of the current playlist(s) (with a duration) or assign the asset directly. https://support.optisigns.com/hc/en-us/articles/18988049363859-Push-Contents-to-your-Screens
- A scheduled content change shows on the Screens page and can be cancelled from Edit. https://support.optisigns.com/hc/en-us/articles/18988049363859-Push-Contents-to-your-Screens and https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- For an asset, **Scale** (None, Fit, Stretch, Zoom); for some documents a **Duration** (≥ 4 s per page). **Orientation**: Landscape, Rotate 90/180/270. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- **Preview** in Edit Screen, or from the screen list, shows new content before saving. https://support.optisigns.com/hc/en-us/articles/360035739414-How-to-Preview-a-Screen

### Folders and organisation
- Screens can be organised in folders; folder security and sharing apply to the Screens page as well. https://support.optisigns.com/hc/en-us/articles/360044600474-Folder-Level-Permissions and https://support.optisigns.com/hc/en-us/articles/18986181635859-How-to-Share-Contents-with-Other-Users-Teams
- **OnHold Devices** is a special folder: a screen placed there stops showing content and stops counting against the licence count; moving it back needs a free licence. Needs Owner/Super Admin/Admin; available from the Free plan. https://support.optisigns.com/hc/en-us/articles/1500003244381-About-the-OnHold-Devices-Folder
- A screen can be moved to another team ("Move To Team"), which can fail if that team's screen limit is reached. https://support.optisigns.com/hc/en-us/articles/1500003161182-How-to-move-screen-to-other-team
- Tags label screens for searching and pushing to groups. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Screens with a **Location** set appear on a map view and can be selected by area. https://support.optisigns.com/hc/en-us/articles/4407068788883-Map-View-Screen-Location-settings

### Screen settings (Edit Screen)
- Basics: Device Name, Tags, Content Type, Scale, Duration, Orientation. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Advanced: Functional Location, Location, Background Type (Default, Color, Image, Transparent), Content Tag Rule, Sync Play, Video Player (Linux only), Show Downloading Status, Preload Assets in Playlist, Show Offline Indicator, Mute. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- More: Lock Down, Playback Control, Use External Storage, Proof of Play, Preload Playlist, Brightness 0–100, Volume 0–100, Remote Control, Allow Remote Support, AI and Sensor add-ons, External COM, Video Wall, up to 10 custom Device Additional Attributes, Device Info. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Operational Schedule (device and TV on/off, volume, brightness, download windows): default "Every day 04:00AM - 11:59PM"; custom ones need Pro Plus; not on Roku, Apple TV or Samsung Tizen. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Many options depend on device type and plan; options not offered for a device do not appear. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Remote commands (Reboot, screenshot, Wi-Fi, time zone, device info, history, Refresh & Relaunch, Identify Screen for 30 s). https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do

### How a screen picks up changes
- **Polling Interval**: how often the device checks for new content, 4 to 86,400 seconds, adjustable per screen (gear next to Polling Interval). The default value is not stated in the article. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- **Heartbeat Interval**: how often the device checks in, 5 to 3,600 seconds; decides how fast the portal shows online/offline. https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do
- Another article says the app reports status every 30 seconds and the portal marks a screen offline after 10 minutes without contact. https://support.optisigns.com/hc/en-us/articles/360016484473-Why-Does-My-Screen-Show-as-Offline-on-the-Web-Portal
- When a playlist or its items change, the content on screens updates automatically. https://support.optisigns.com/hc/en-us/articles/28295074995859-How-to-Manage-and-Edit-Your-Playlist-Settings
- While content downloads, a status can be shown on the screen (Android, Fire TV, Windows, Linux, Raspberry Pi); "Preload Assets in Playlist" and "Preload Playlist" download ahead in the background. https://support.optisigns.com/hc/en-us/articles/12947300131731-Show-Hide-downloading-status-on-your-Player and https://support.optisigns.com/hc/en-us/articles/360048914673-Edit-Screen-What-Does-Each-Option-Do

### Offline behaviour
- Downloadable content (pictures, videos, documents) is downloaded to the device, so a lost connection does not stop playback. https://support.optisigns.com/hc/en-us/articles/360016376793-What-happen-if-internet-connection-is-lost
- On reconnect the device syncs changes made in the portal while it was offline and receives the latest assignment. https://support.optisigns.com/hc/en-us/articles/360016376793-What-happen-if-internet-connection-is-lost and https://support.optisigns.com/hc/en-us/articles/360016484473-Why-Does-My-Screen-Show-as-Offline-on-the-Web-Portal
- Live-connection content (YouTube, Vimeo, social media) is interrupted offline; in a mixed playlist the live items are skipped. https://support.optisigns.com/hc/en-us/articles/360016376793-What-happen-if-internet-connection-is-lost
- Optional **Show Offline Indicator** (off by default, per screen): a "Device is offline" badge about 1 minute after the connection drops; not offered on Roku, BrightSign, LG webOS Signage, embedded devices. https://support.optisigns.com/hc/en-us/articles/12498801963027-Show-Offline-Indicator-Feature
- A screen shows offline in the portal if the app is not open on the device or the network is down. https://support.optisigns.com/hc/en-us/articles/360016484473-Why-Does-My-Screen-Show-as-Offline-on-the-Web-Portal

---

## Things Khang should check in the trial

Target: about two hours in one Pro Plus trial account (14 days, 2 screens, 1 GB; https://support.optisigns.com/hc/en-us/articles/37966066335891-Getting-Started-with-an-OptiSigns-Free-Trial). Use a Mac or Windows computer as a test screen so no hardware is needed: https://support.optisigns.com/hc/en-us/articles/360021856013-Use-Your-Mac-Windows-Device-as-a-Test-Screen (not read in detail; check it first). Record what you see in `findings.md`.

Assets (about 30 min)
1. Which file types does upload actually accept? Try an MP3, a WEBP and a .mov. Articles disagree about audio.
2. Does a file above the Free-plan 25 MB or a 1 GB+ file get rejected, and with what message? What is the real per-file limit in the trial?
3. What does the account show for storage used and limit? Does a file in Trash still count?
4. Does Replace Asset reject a different media type (image replaced by a video, PDF by an image)? What happens to the duration and the file name?
5. What name does Duplicate give, and does the copy keep tags, folder and live/expire settings?
6. Is the menu item "Delete" or "Move to Trash" today, and does a file used in a playlist warn before deletion?
7. Can folders nest, to what depth, and what happens to the contents when a folder is deleted or moved?

Playlists (about 30 min)
8. New items default to 20 s; what duration does a video get by default (its own length?), and what happens if you type 3 s (minimum is stated as 4 s)?
9. Does a nested playlist cut off or repeat as described? Is there any loop protection (playlist inside itself, A in B in A)?
10. Does Play Every, Shuffle and Resume-on-next-play work on a trial (Pro Plus)? Does Shuffle apply to nested items?
11. What happens at the Free-plan limit of 30 items / 200 MB (cannot test in a Pro Plus trial, so note as untested)?
12. If an asset is replaced or deleted while in a playlist, what does the playlist show?

Schedules (about 30 min)
13. Overlap: create two overlapping events, save anyway, and check which one plays. The article says "most recently updated" wins; does editing the other flip it?
14. Does a recurring event that crosses midnight, or a daylight-saving change, play as expected? Does an event with an end in a different day work?
15. Is the account-wide default applied to existing schedules or only new ones? The two schedule articles disagree.
16. Does an event give a way to say "all day"? Is there a limit on the number of events or on how far ahead/behind a recurrence goes?
17. Does "Delete this event / All events" on a series behave as stated? Is an event that ends exactly when another starts treated as an overlap?
18. Per-screen time zone: change the test screen's time zone and see if the same event shifts.

Screens (about 30 min)
19. How long is a pairing code valid, and can one code pair twice? What does the player show when the portal rejects a code?
20. How quickly does a change reach a running test screen (default polling interval)? Time one playlist edit and one new push. The articles give 4 to 86,400 s for polling and 30 s / 10 min for status, but no default.
21. Disconnect the test player's network, change the playlist in the portal, then reconnect; confirm the update arrives and which content keeps playing meanwhile.
22. Unpair from the portal while the player is running: what does the player show? What happens to its history and its assignments?
23. Push Now vs Schedule vs Temporarily: confirm the revert and cancel behaviour, and what happens to a scheduled change if the screen is offline at go-live time.
24. Screens folders: create one, move a screen into it, check that content assignment is unaffected.

Not decided by the articles (not for the trial; for Khang to decide whether they are in or out of Brief A's scope): Operational Schedules (power on/off), Split Screen, apps/templates/feeds as playlist items, content tags, Trash, folder permissions and sharing. [KHANG: which of these are in scope for the plan?]
