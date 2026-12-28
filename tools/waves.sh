#!/usr/bin/env bash
# Commit and push run folders while a run writes to them, until all of them are finished: tools/waves.sh runs/live-test runs/live-past
# Each wave goes through tools/save.sh and takes only these folders. WAVE_MINUTES sets the pace (default 60).
set -u
cd "$(git rev-parse --show-toplevel)"
while true; do
  over=$(cat "${@/%//meta.json}" 2>/dev/null | jq -s --argjson n $# 'length == $n and all(.finished)')
  state=$(cat "${@/%//meta.json}" 2>/dev/null | jq -s -r '"\(map(.answered + .blocked) | add // 0) of \(map(.planned_items) | add // 0)"')
  tools/save.sh "Answers of the live run: $state" "$@" || echo "this wave was not saved; the next one tries again" >&2
  [ -n "$(git log '@{u}..' --oneline 2>/dev/null)" ] && git push -q origin HEAD  # left over from a wave that could not be pushed
  [ "$over" = true ] && [ -z "$(git status --porcelain -- "$@")" ] && [ -z "$(git log '@{u}..' --oneline 2>/dev/null)" ] && break
  sleep $((${WAVE_MINUTES:-60} * 60))
done
echo "all answers are saved"
