#!/usr/bin/env bash
# Start whatever part of the live run is not running: the requests, the hourly backup, the provisional figures. Safe to repeat.
# After a restart of the machine, or in a new one with .venv set up, this is the only command needed: finished answers are not asked again.
set -u
cd "$(git rev-parse --show-toplevel)"; . .venv/bin/activate; mkdir -p .gd2
done_with() { [ -f "$1/meta.json" ] && jq -e '.finished' "$1/meta.json" >/dev/null; }
begin() {  # name, pattern, command
  if pgrep -f "$2" >/dev/null; then echo "$1: running"; else setsid nohup ${@:3} >> ".gd2/$1.log" 2>&1 < /dev/null & echo "$1: started"; fi
}
if done_with runs/live-test && done_with runs/live-past; then echo "run: finished"; exit; fi
begin run "gd2 run --all --pilot" gd2 run --all --pilot runs/live-pilot --wait
begin waves "tools/waves.sh runs/live-test" tools/waves.sh runs/live-test runs/live-past
[ -f runs/live-test/meta.json ] && begin watch "gd2 watch --run-dir runs/live-test" gd2 watch --run-dir runs/live-test --past-run runs/live-past --every 1h --to docs/site
# The learning curve needs up to 7.5 GB; if memory runs short it is stopped first
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
grep -qs "all trained" .gd2/curve-v3.log .gd2/logs/curve-v3.log || begin curve-v3 "tools/learn_curve.py" nice -n 10 python tools/learn_curve.py --workers 2
exit 0
