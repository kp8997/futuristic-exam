#!/usr/bin/env bash
# Run on the server by the deploy workflow (also safe to run by hand).
# Builds the image, prepares the output dir and installs the daily cron entry.
# It does not run the full sync.
set -euo pipefail

task_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
env_file="$task_dir/.env"
image="optibot-kb:latest"
marker="# optibot-kb daily sync"

if [ ! -f "$env_file" ]; then
  echo "ERROR: $env_file does not exist." >&2
  echo "Create it once: cp $task_dir/.env.sample $env_file, then fill in GEMINI_API_KEY." >&2
  exit 1
fi

# Host folder for last_run.json and last_run.log: OUTPUT_DIR from .env, else a default.
# The file is read with grep, never sourced, so its contents are not executed.
output_dir="$(grep -E '^OUTPUT_DIR=' "$env_file" | tail -n 1 | cut -d= -f2- | tr -d '"'"'" || true)"
output_dir="${output_dir:-/var/lib/optibot}"
case "$output_dir" in
  /*) ;;
  *) echo "ERROR: OUTPUT_DIR in $env_file must be an absolute path (got '$output_dir')." >&2; exit 1 ;;
esac

echo "Building $image"
docker build -t "$image" "$task_dir"

# The container runs as uid 1000 and writes into this folder.
sudo mkdir -p "$output_dir"
if [ "$(stat -c %u "$output_dir")" != "1000" ]; then
  sudo chown 1000:1000 "$output_dir"
fi
# nginx (www-data) must be able to read the two files.
sudo chmod 755 "$output_dir"

# The container sees the folder as /out; -e after --env-file wins over OUTPUT_DIR in .env.
run_args=(--rm --env-file "$env_file" -v "$output_dir:/out" -e OUTPUT_DIR=/out)

# The smoke test writes its log into a throwaway folder, so output_dir only holds real runs.
echo "Smoke test (dry run, no network calls)"
smoke_dir="$(mktemp -d)"
trap 'sudo rm -rf "$smoke_dir"' EXIT  # files in it belong to uid 1000
sudo chown 1000:1000 "$smoke_dir"
docker run --rm --env-file "$env_file" -v "$smoke_dir:/out" -e OUTPUT_DIR=/out \
  "$image" python main.py --dry-run

# Cron: drop our old lines, keep everything else, append ours at the end.
# Ubuntu's cron ignores CRON_TZ and the server clock is UTC, so the time is written in UTC:
# 19:00 UTC = 02:00 Asia/Ho_Chi_Minh (Vietnam has no daylight saving, so it never shifts).
# The grep still removes a CRON_TZ line left by an older deploy.
entry="0 19 * * * docker run ${run_args[*]} $image >/dev/null 2>&1"
existing="$(crontab -l 2>/dev/null || true)"
{
  printf '%s\n' "$existing" | grep -v -e "$marker" -e '^CRON_TZ=Asia/Ho_Chi_Minh$' -e 'optibot-kb:latest' -e '^$' || true
  echo "$marker"
  echo "$entry"
} | crontab -

echo "Deployed. Daily sync at 19:00 UTC (02:00 Asia/Ho_Chi_Minh), output in $output_dir"
