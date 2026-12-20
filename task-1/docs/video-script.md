# Demo video script (3 minutes)

One requirement per scene. The scenes are numbered in the order you record them; record them in this order, in one take or one scene at a time. Times are targets and add up to about 3 minutes.

**Where each scene runs:** laptop (1, 2, 3, 8), server over SSH (4, 7), browser (5, 6). Open the SSH session in scene 4 and keep it open while you do scenes 5 and 6 in the browser; scene 7 returns to it. Laptop commands run from `task-1/` with the venv active.

| # | Time | Requirement | Where |
|---|------|-------------|-------|
| 1 | 0:00-0:25 | Scrape to Markdown | laptop |
| 2 | 0:25-1:00 | Upload log with counts, then second run skips | laptop |
| 3 | 1:00-1:30 | Answer with citation | laptop |
| 4 | 1:30-1:55 | Daily job in Docker on the server | SSH |
| 5 | 1:55-2:15 | GitHub Actions deploy | browser |
| 6 | 2:15-2:35 | Public run record | browser |
| 7 | 2:35-2:50 | Daily cron entry | SSH (same session as scene 4) |
| 8 | 2:50-3:05 | Tests pass | laptop |

## 1. Scrape output (0:25)
Say: "The job reads the help center API and writes one Markdown file per article."
```bash
python main.py --scrape-only && ls articles | head -5 && ls articles | wc -l && head -12 articles/$(ls articles | head -1)
```
On screen: "Wrote 399 files to articles", five file names, the count, and the start of one file: a title, then `Article URL:` and clean Markdown with no navigation or ads.

## 2. Upload log with counts, then a second run (0:35)
Say: "I use a separate demo store, so the real knowledge base is not touched. Each file is uploaded with 400-token chunks."
```bash
STORE_DISPLAY_NAME=optibot-demo python main.py --limit 5 && cat last_run.json
```
On screen: a log line `Created store optibot-demo`, then `Files uploaded: 5`, `Chunks (estimate): N`, and `added=5 updated=0 skipped=0 failed=0`; `last_run.json` with all fields and `status: "ok"`. Say that the chunk count is an estimate, because the API does not return one.

Then run the exact same command again:
```bash
STORE_DISPLAY_NAME=optibot-demo python main.py --limit 5 && cat last_run.json
```
On screen: `Reusing store optibot-demo`, `Files uploaded: 0` and `added=0 updated=0 skipped=5 failed=0`.
Say, in one line: "Updated means an article's hash changed; that case is covered by the tests."

Why this is safe, checked in the code: an environment variable set on the command line wins over the same name in `.env` (dotenv does not override existing variables), and the store is found by its display name, so `optibot-demo` is a different store from `optibot-kb`.
Before recording, the demo store must not exist yet, or the first run will show `skipped=5`. If you rehearsed, delete the store `optibot-demo` first (Google AI Studio, or the API) or use another name such as `optibot-demo2`.

## 3. Answer with citation (0:30)
Say: "Questions are answered only from the uploaded docs."
```bash
python ask.py "How do I add a YouTube video?"
```
On screen: up to 5 bullets, `Article URL:` lines, then "Cited sources:" with URLs from the retrieved documents. Open one URL in the browser to show it is the right article. This uses the real store (`optibot-kb`), not the demo one.

## 4. Daily job in Docker, on the server (0:25)
Say: "The same job runs as a Docker container on my server. On a filled store it skips everything."
```bash
ssh <user>@<server>
cd ~/futuristic-exam-deploy/task-1
docker run --rm --env-file .env -v /var/lib/optibot:/out -e OUTPUT_DIR=/out optibot-kb:latest; echo $?
```
On screen: the log ending with `added=0 updated=0 skipped=399 failed=0` (about 20 seconds), then `0`. Say that this also refreshes the public record shown in scene 6. Leave this SSH session open. Do not run `cat .env`.

## 5. GitHub Actions deploy (0:20)
Say: "Pushing to master runs the tests and deploys to my own server over SSH."
Browser: repository -> Actions -> the latest green `deploy` run.
On screen: green `verify` job (pytest) and green `deploy` job (environment `production`); open "Deploy over SSH" and scroll to `Deployed. Daily sync at 19:00 UTC (02:00 Asia/Ho_Chi_Minh), output in /var/lib/optibot`.

## 6. Public run record (0:20)
Say: "The last run is public, so anyone can check it."
Browser: `https://etymologies.duckdns.org/futuristic/last_run.json`, then `https://etymologies.duckdns.org/futuristic/last_run.log`.
On screen: JSON with `status: "ok"`, `skipped: 399` and a timestamp from scene 4, then the readable log. Try `https://etymologies.duckdns.org/futuristic/` to show 404.

## 7. Daily cron entry (0:15)
Say: "A daily cron entry runs the container at 02:00 Ho Chi Minh time, which is 19:00 UTC on the server."
Switch back to the SSH session from scene 4 (keep it open through scenes 5 and 6):
```bash
crontab -l | tail -2
```
On screen: `# optibot-kb daily sync` and `0 19 * * * docker run --rm --env-file ... optibot-kb:latest`. The key is not in this line. Then `exit`.

## 8. Tests (0:15)
Say: "The tests need no network."
```bash
python -m pytest -q
```
On screen: a row of dots and `69 passed`.

## Before recording
- The `.env` must not appear on screen; do not run `cat .env`. The SSH session shows no key either.
- Scene 2 needs a demo store that does not exist yet (see above); scene 3 and scene 4 need the full `optibot-kb` store, which is already filled.
- Replace `<user>@<server>` in scene 4 and hide the host name if you like.
- Run scene 4 before scene 6, so the public record shows a fresh run.
