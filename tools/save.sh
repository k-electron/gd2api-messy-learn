#!/usr/bin/env bash
# Commit and push, unless something in it looks like a secret or is too large: tools/save.sh "message" [paths]
# Without paths it takes everything. Name the paths while others are still editing.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
exec 9>.git/save.lock; flock 9  # one at a time: the live run saves its waves with this script too
# Always the owner's GitHub identity with the no-reply address, whatever this machine is set to
export GIT_AUTHOR_NAME=k-electron GIT_AUTHOR_EMAIL=7101641+k-electron@users.noreply.github.com
export GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
message=$1; shift
git reset -q
if [ $# -gt 0 ]; then git add -A -- "$@"; else git add -A; fi
if git diff --cached -U0 | rg -a -n '^\+.*(AIza[0-9A-Za-z_-]{35}|AQ\.[0-9A-Za-z_-]{30,}|gh[pousr]_[0-9A-Za-z]{30,}|github_pat_|sk-[0-9A-Za-z_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY)' | rg -v -i 'fake|example'; then
  echo "Looks like a secret: nothing committed" >&2; git reset -q; exit 1
fi
big=$(git diff --cached --name-only --diff-filter=AM -z | xargs -0 -r du -k 2>/dev/null | awk '$1 > 50000')
if [ -n "$big" ]; then echo "Too large for GitHub: $big" >&2; git reset -q; exit 1; fi
git diff --cached --quiet && { echo "nothing to save"; exit 0; }
git commit -q -m "$message

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019VCFSgFHjnPLw3yXPwsdCV"
for i in 1 2 3 4; do git push -q -u origin HEAD 2>&1 | rg -v '^remote' || true; [ "$(git rev-parse HEAD)" = "$(git rev-parse '@{u}')" ] && break; sleep $((2**i)); done
git log --oneline -1; git status -sb | head -1
