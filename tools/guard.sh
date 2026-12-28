#!/usr/bin/env bash
# Watch the live run for a while and say why it ended: a part stopped, no new answers, the run is finished, or time is up.
# An idle cloud session is shut down with everything that runs in it. This, as a background task of the session, keeps it open.
# tools/guard.sh [minutes]
cd "$(git rev-parse --show-toplevel)"
until_=$(( $(date +%s) + ${1:-115} * 60 ))
answered() { cat runs/live-{test,past}/meta.json | jq -s 'map(.answered + .blocked) | add'; }
first=$(answered); began=$(date +%s)
why="time is up"
while [ "$(date +%s)" -lt $until_ ]; do
  sleep 60
  if jq -se 'all(.finished)' runs/live-{test,past}/meta.json > /dev/null 2>&1; then why="THE RUN IS FINISHED"; break; fi
  if ! pgrep -f "gd2 run --all" > /dev/null; then why="THE RUN HAS STOPPED"; break; fi
  pgrep -f "tools/waves.sh runs" > /dev/null || { why="THE HOURLY BACKUP HAS STOPPED"; break; }
  pgrep -f "gd2 watch" > /dev/null || { why="THE PROVISIONAL FIGURES HAVE STOPPED"; break; }
done
now=$(answered)
echo "$why. $now answered, $((now - first)) in $(( ($(date +%s) - began) / 60 )) minutes. Errors: $(cat runs/live-{test,past}/meta.json | jq -s 'map(.errors) | add')."
.venv/bin/gd2 quota | tr -d '\n ' | cut -c1-120; echo
tail -n 1 .gd2/run.log .gd2/waves.log .gd2/watch.log; tail -qn 1 .gd2/curve-v3.log .gd2/logs/curve-v3.log
