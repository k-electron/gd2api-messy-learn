#!/usr/bin/env bash
# While a run writes to its folders: every 20 minutes compute the provisional figures and publish them on the results page, every hour
# commit and push the answers too, until all folders are finished: tools/waves.sh runs/live-test runs/live-past
# The first folder holds the test orders, the second the past orders. Everything goes through tools/save.sh. It also moves main, from which
# the site is served, so commit only finished work while it runs. FIGURE_MINUTES and WAVES (rounds between two saves of the answers) set the pace.
set -u
cd "$(git rev-parse --show-toplevel)"
figures=docs/site/results.json round=0
while true; do
  over=$(cat "${@/%//meta.json}" 2>/dev/null | jq -s --argjson n $# 'length == $n and all(.finished)')
  state=$(cat "${@/%//meta.json}" 2>/dev/null | jq -s -r '"\(map(.answered + .blocked) | add // 0) of \(map(.planned_items) | add // 0)"')
  gd2 watch --run-dir "$1" --past-run "$2" --to docs/site --once > .gd2/watch.log 2>&1 || echo "$(date +%H:%M) no new figures, see .gd2/watch.log" >&2
  if [ "$over" = true ] || [ $((round % ${WAVES:-3})) = 0 ]; then what=("$@") title="Answers of the live run"; else what=() title="Provisional figures"; fi
  [ -f $figures ] && what+=($figures)
  [ ${#what[@]} = 0 ] || tools/save.sh "$title: $state" "${what[@]}" || echo "this wave was not saved; the next one tries again" >&2
  [ -n "$(git log '@{u}..' --oneline 2>/dev/null)" ] && git push -q origin HEAD  # left over from a wave that could not be pushed
  git push -q origin HEAD:main 2>&1 | grep -v '^remote' >&2
  [ "$over" = true ] && [ -z "$(git status --porcelain -- "$@")" ] && [ -z "$(git log '@{u}..' --oneline 2>/dev/null)" ] && break
  round=$((round + 1)); sleep $((${FIGURE_MINUTES:-20} * 60))
done
echo "all answers are saved"
