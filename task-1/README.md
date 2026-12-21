# OptiBot knowledge-base sync

A job that scrapes the OptiSigns help center (Zendesk API) into one Markdown file per article and keeps a Google Gemini File Search store in sync with them. `ask.py` then answers questions from that store and cites the article URLs. Relative links inside articles are turned into absolute support.optisigns.com links on purpose, because the Markdown files are read outside the help center.

Demo video: https://drive.google.com/drive/folders/1h4vVgUvA_kL41b-ZwK-6Fe5grsK3C4SV

## Setup
```bash
cp .env.sample .env        # fill in GEMINI_API_KEY; the other settings have defaults
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py                                  # daily sync: scrape, convert, upload new/changed
python main.py --dry-run                        # setup check, no network calls
python ask.py "How do I add a YouTube video?"   # answer + cited Article URL lines
python -m pytest -q                             # tests (no network)

docker build -t optibot-kb:latest .
docker run --rm --env-file .env -v "$PWD/out":/out -e OUTPUT_DIR=/out optibot-kb:latest
```
No quotes around values - docker `--env-file` keeps them. `API_KEY` is accepted too, when `GEMINI_API_KEY` is empty (for example `docker run -e API_KEY=...`).
`last_run.json` and `last_run.log` are written to `OUTPUT_DIR` (default: this folder). Exit code 0 means every article synced.

## Chunking
Each file is uploaded with 400-token chunks and 40 tokens of overlap (`CHUNK_TOKENS`, `CHUNK_OVERLAP`). Help articles are short, so small chunks keep each retrieved passage on one topic and make citations tighter. The API does not return a chunk count, so the number in the log and report is an estimate (tokens / (400 - 40), with tokens approximated from characters).

## Delta
The SHA-256 of each article's Markdown is stored as document metadata (with `article_id` and `url`). Each run compares it with the store: **added** (new article), **updated** (hash changed: new copy uploaded, old one deleted), **skipped** (same hash) or **failed** (recorded, the run goes on). If an article has several documents, the newest is kept and the older ones are deleted. The run stops early after 5 consecutive quota (429) failures. Status is `ok`, `partial` (some failed) or `error`.

## Daily job
Pushes to `master` that touch `task-1/` run tests, then deploy over SSH to Khang's own server (`.github/workflows/deploy.yml`, steps in [docs/deploy.md](docs/deploy.md)). Cron on the server runs the container daily at 19:00 UTC (02:00 Asia/Ho_Chi_Minh). The latest run is public:
- https://etymologies.duckdns.org/futuristic/last_run.json
- https://etymologies.duckdns.org/futuristic/last_run.log

All times in `last_run.json` and `last_run.log` are UTC (the `+00:00` suffix), not Vietnam time; add 7 hours for Asia/Ho_Chi_Minh. For example, `19:00 UTC` on 20 Dec is 02:00 on 21 Dec in Vietnam.

![OptiBot answering: How do I add a YouTube video?](docs/screenshot.png)

## Cut, and next
- A failed article is retried only by the next daily run.
- No alerting when a run fails; only the public `last_run.json` status.
- Next: delete store documents for articles removed from the help center, and a nightly answer-quality check with `ask.py`.

Plan and design by Khang Phan. Implemented with AI assistance under Khang's direction; reviewed and tested by Khang.
