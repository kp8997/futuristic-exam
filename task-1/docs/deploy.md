# Deploying OptiBot sync

Every push to `master` that touches `task-1/**` runs the `deploy` workflow:

1. **verify**: install requirements, `bash -n` on the deploy script, pytest.
2. **deploy**: copy the committed files to the server over SSH (same pattern as
   system-relay-agent), then run `task-1/deploy/deploy.sh` there. The script
   builds the Docker image `optibot-kb:latest`, prepares the output folder,
   smoke-tests with `--dry-run` and installs the daily cron entry.

The deploy does **not** run the full sync. Cron does, once a day.

## A. GitHub (once)

1. Repository -> Settings -> Environments -> New environment, name it
   `production`. Under "Deployment branches and tags" choose "Selected
   branches and tags" and add `master`, so only master can use its secrets.
2. In that environment add the secrets. You can reuse the same server and key
   values as the system-relay-agent repo:
   - `SERVER_IP` (required): the server's address.
   - `SSH_PRIVATE_KEY` (required): the private key that can log in.
   - `SERVER_USER` (optional, default `ubuntu`).
   - `SERVER_PORT` (optional, default `22`).

   The deploy job fails early with a clear message if one of the required two is
   empty. `GEMINI_API_KEY` is not a GitHub secret; see B2.

## B. Server (once, over SSH)

1. Docker must be installed and the deploy user must be able to run it without
   sudo (`docker ps` works). The user also needs passwordless `sudo` for one
   `chown` (the default `ubuntu` user on Oracle Cloud has it).
2. Create the env file. The workflow keeps this file on every deploy, and it is
   never in the repo:
   ```bash
   mkdir -p ~/futuristic-exam-deploy/task-1
   cd ~/futuristic-exam-deploy/task-1
   ```
   Make `.env` from the sample, or by hand with the same names:
   ```
   GEMINI_API_KEY=<paste your key>
   OUTPUT_DIR=/var/lib/optibot
   ```
   `OUTPUT_DIR` must be an absolute path on the server. The container sees it
   as `/out`. Then `chmod 600 .env`. (After the first deploy,
   `task-1/.env.sample` is in that folder too; you can `cp .env.sample .env`
   and edit.)
3. Push to master (or run the `deploy` workflow by hand from the Actions tab)
   so the first deploy happens. It builds the image, creates `OUTPUT_DIR`
   owned by uid 1000, and installs this crontab block, leaving your other
   lines alone:
   ```
   # optibot-kb daily sync
   0 19 * * * docker run --rm --env-file .../task-1/.env -v <OUTPUT_DIR>:/out -e OUTPUT_DIR=/out optibot-kb:latest >/dev/null 2>&1
   ```
   It runs every day at 19:00 UTC, which is 02:00 Asia/Ho_Chi_Minh. The time is
   written in UTC because Ubuntu's cron ignores `CRON_TZ` and the server clock
   is UTC; Vietnam has no daylight saving, so the two never drift apart.
4. Do the first full sync by hand (about an hour on an empty store, under a minute when the store is already filled), so you can watch it:
   ```bash
   cd ~/futuristic-exam-deploy/task-1
   docker run --rm --env-file .env -v /var/lib/optibot:/out -e OUTPUT_DIR=/out optibot-kb:latest
   echo $?
   cat /var/lib/optibot/last_run.json
   ```
   (If your `.env` sets a different `OUTPUT_DIR`, use that path instead of
   `/var/lib/optibot`.) Exit code 0 means every article was synced.

   Note: the deploy's smoke test writes into a temporary folder that is removed
   afterwards, so `OUTPUT_DIR` (and the public files) only ever hold real runs.

## C. nginx (once)

Add this inside the existing `server { ... }` block of your public domain, with
`/var/lib/optibot` replaced by your `OUTPUT_DIR` if you changed it. It serves exactly
two files, with no directory listing; every other path under `/futuristic/`
returns 404.

```nginx
location = /futuristic/last_run.json {
    alias /var/lib/optibot/last_run.json;
    default_type application/json;
    autoindex off;
}
location = /futuristic/last_run.log {
    alias /var/lib/optibot/last_run.log;
    default_type text/plain;
    autoindex off;
}
location /futuristic/ {
    return 404;
}
```

Then:
```bash
sudo nginx -t && sudo systemctl reload nginx
```

nginx needs to read the files and walk the path. The deploy script sets the
output folder to mode 755 and `/var/lib` is world-readable, so this should just
work. If you still get a 403, run `namei -l /var/lib/optibot/last_run.json` and
look for a folder that nginx's user cannot enter. The log never contains the API
key, but read it once before making the server public.

Check from outside: `curl -i https://etymologies.duckdns.org/futuristic/last_run.json`.
