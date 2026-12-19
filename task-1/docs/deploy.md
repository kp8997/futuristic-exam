# Deploying OptiBot sync to your server

The job runs once a day from cron as a Docker container. GitHub Actions only
tests the code and rebuilds the image (`optibot-kb:latest`) on the server. The
daily run does not need GitHub.

Do these steps on the server, in order.

## 1. Install Docker
Follow https://docs.docker.com/engine/install/ for your distribution, then check
`docker run --rm hello-world`.

## 2. Create the env file (the only place the key lives)
```bash
sudo mkdir -p /etc/optibot
sudo tee /etc/optibot/optibot.env >/dev/null <<'EOF'
GEMINI_API_KEY=paste-your-key-here
EOF
sudo chown root:root /etc/optibot/optibot.env
sudo chmod 600 /etc/optibot/optibot.env
```
Other settings (`STORE_DISPLAY_NAME`, `MODEL`, ...) are optional. Add them in the
same file, one `NAME=value` per line, no quotes.

## 3. Create the output directory
The container runs as uid 1000 and writes `last_run.json` and `last_run.log` here.
```bash
sudo mkdir -p /var/lib/optibot
sudo chown 1000:1000 /var/lib/optibot
```

## 4. Install the GitHub Actions runner
In GitHub: repository -> Settings -> Actions -> Runners -> New self-hosted runner
(Linux). Run the commands it shows, as a normal user (not root). When
`./config.sh` asks for labels, add `optibot`. Then install it as a service:
```bash
sudo ./svc.sh install
sudo ./svc.sh start
```
Add the runner's user to the docker group so the workflow can build images, then
restart the service:
```bash
sudo usermod -aG docker <runner-user>
sudo ./svc.sh stop && sudo ./svc.sh start
```

## 5. Build the image once
Either push a change under `task-1/` (the workflow builds it), or start the
`deploy` workflow by hand from the Actions tab (Run workflow). Check with
`docker images optibot-kb`.

## 6. Test one run by hand
```bash
docker run --rm --env-file /etc/optibot/optibot.env \
  -v /var/lib/optibot:/out -e OUTPUT_DIR=/out optibot-kb:latest
echo $?
cat /var/lib/optibot/last_run.json
```
Exit code 0 means every article was synced. The first run uploads all articles
(about an hour); later runs only upload what changed.

## 7. Schedule it daily (cron, Asia/Ho_Chi_Minh)
Use `CRON_TZ` so the time is fixed in Ho Chi Minh time whatever the server clock
says (supported by cronie and Debian/Ubuntu cron; check `man 5 crontab`).
`sudo tee /etc/cron.d/optibot`:
```
CRON_TZ=Asia/Ho_Chi_Minh
0 2 * * * root docker run --rm --env-file /etc/optibot/optibot.env -v /var/lib/optibot:/out -e OUTPUT_DIR=/out optibot-kb:latest >/dev/null 2>&1
```
This runs every day at 02:00 Ho Chi Minh time. Output goes to
`/var/lib/optibot/last_run.log`. Check the next morning with
`cat /var/lib/optibot/last_run.json`.

If your cron ignores `CRON_TZ`, use a systemd timer instead: set
`OnCalendar=*-*-* 02:00:00 Asia/Ho_Chi_Minh` in a `.timer` that starts a oneshot
`.service` running the same `docker run` command.

## 8. Serve the two files with nginx
Add this inside your existing `server { ... }` block, then
`sudo nginx -t && sudo systemctl reload nginx`. It serves exactly two files under
`/futuristic/`, with no directory listing; every other path under `/futuristic/`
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
nginx must be able to read the files: `/var/lib/optibot` is owned by uid 1000, so
run `sudo chmod 755 /var/lib/optibot` if nginx gets a 403. The log contains no
secrets (the key is never logged), but check it once before making the server
public.

Check from outside: `curl -i https://<your-host>/futuristic/last_run.json`.
