# Demo video script (3 minutes)

One requirement per scene. Run commands from `task-1/` with the venv active, unless a scene says otherwise. Times are targets.

| # | Time | Requirement |
|---|------|-------------|
| 1 | 0:00-0:25 | Scrape to Markdown |
| 2 | 0:25-0:55 | Upload log with counts |
| 3 | 0:55-1:25 | Answer with citation |
| 4 | 1:25-1:50 | Second run skips unchanged |
| 5 | 1:50-2:10 | GitHub Actions deploy |
| 6 | 2:10-2:30 | Public run record |
| 7 | 2:30-2:45 | Daily cron entry |
| 8 | 2:45-3:00 | Tests pass |

## 1. Scrape output (0:25)
Say: "The job reads the help center API and writes one Markdown file per article."
```bash
python main.py --scrape-only && ls articles | head -5 && ls articles | wc -l && head -12 articles/$(ls articles | head -1)
```
On screen: "Wrote N files to articles" (N about 399), five file names, the count, and the start of one file: a title, then `Article URL:` and clean Markdown with no navigation or ads.

## 2. Upload log with counts (0:30)
Say: "Each file is uploaded to the Gemini File Search store with 400-token chunks."
Show the log of a real upload (a fresh store, or the recorded first run; use `--limit 5` for a short live one):
```bash
python main.py --limit 5 && cat last_run.json
```
On screen: lines ending in `Files uploaded: N`, `Chunks (estimate): M`, then `added=N updated=0 skipped=0 failed=0`, and `last_run.json` with all fields. Say that the chunk count is an estimate.

## 3. Answer with citation (0:30)
Say: "Questions are answered only from the uploaded docs."
```bash
python ask.py "How do I add a YouTube video?"
```
On screen: up to 5 bullets, `Article URL:` lines, then "Cited sources:" with URLs from the retrieved documents. Open one URL in the browser to show it is the right article.

## 4. Second run shows skipped (0:25)
Say: "A second run uploads nothing, because the hash of every article is unchanged."
```bash
python main.py
```
On screen: the last log line `added=0 updated=0 skipped=399 failed=0` (skipped equals the article count), exit code 0 (`echo $?`).

## 5. GitHub Actions deploy (0:20)
Say: "Pushing to master runs the tests and deploys to my own server over SSH."
In the browser: repository -> Actions -> the latest `deploy` run.
On screen: green `verify` job (pytest) and green `deploy` job (environment `production`); open the deploy log to see `Deployed. Daily sync at 02:00 Asia/Ho_Chi_Minh`.

## 6. Public run record (0:20)
Say: "The last run is public, so anyone can check it."
Browser: `https://etymologies.duckdns.org/futuristic/last_run.json`, then `https://etymologies.duckdns.org/futuristic/last_run.log`.
On screen: JSON with `status: "ok"`, the counts and timestamps from today, then the readable log. Try `https://etymologies.duckdns.org/futuristic/` to show 404.

## 7. Cron entry (0:15)
Say: "A daily cron entry runs the container at 02:00 Ho Chi Minh time."
```bash
ssh <user>@<server> 'crontab -l | tail -4'
```
On screen: `# optibot-kb daily sync`, `CRON_TZ=Asia/Ho_Chi_Minh`, and `0 2 * * * docker run --rm --env-file ... optibot-kb:latest`. Hide the host name if you like; no key is shown.

## 8. Tests (0:15)
Say: "The tests need no network."
```bash
python -m pytest -q
```
On screen: a row of dots and `66 passed` (or the current count).

## Before recording
- The `.env` must not appear on screen; do not run `cat .env`.
- Do scene 4 after scene 2 and scene 3, with the full store in place, so `skipped` equals the article count.
- Replace the server details in scene 7.
