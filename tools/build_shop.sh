#!/usr/bin/env bash
# The final shop, once: people, lives, conversations, sets and tables, then the checks. Photos come last and can be resumed.
#   tools/build_shop.sh          builds data/ anew (about half an hour) and checks it
#   tools/build_shop.sh photos   renders the photos of the shop that is there (repeat it after a stop)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
. .venv/bin/activate
if [ "${1:-}" = photos ]; then exec python -u -m gd2.shop.build --render --processes 2; fi
if ! git diff --quiet HEAD -- gd2 data/source; then echo "Commit gd2/ and data/source first: the shop must match the code that made it" >&2; exit 1; fi
rm -rf data/store/photos   # another shop's photos
python -u -m gd2.shop.build --processes 3
python -m gd2.shop.benchmarks
python -m gd2.shop.chains
