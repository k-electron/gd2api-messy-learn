"""Train the models of the learning curve and keep their estimates. Compares nothing with the truth: that is done once, at the end, by `python -m gd2.shop.curve`,
which finds what was trained here. Stop it at any time; it goes on where it stopped.

    python tools/learn_curve.py --draws 1      one sample of each size, to see how long it takes
    python tools/learn_curve.py                all of them
"""

import argparse
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gd2.shop import curve
from gd2.shop.store import STORE_DIR


def link(place: Path, name: Path) -> None:
    """`name` is where curve.py looks. The files lie in `place`."""
    place.mkdir(parents=True, exist_ok=True)
    if not name.exists():
        name.symlink_to(place.resolve(), target_is_directory=True)
    if name.resolve() != place.resolve():
        raise SystemExit(f"{name} exists already and is not {place}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--draws", type=int, default=curve.DRAWS)
    parser.add_argument("--sizes", type=int, nargs="*", default=curve.SIZES, help="lines per sample; all lines are always added")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    place = curve.ROOT / "data" / "models" / "curve"  # committed: hours of work that a new machine finds again
    link(place, curve.CACHE)
    Path("/proc/self/oom_score_adj").write_text("1000")  # if memory runs short this one is stopped, not the live run
    began = time.time()

    def say(text: str) -> None:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20
        print(f"{time.time() - began:7.0f} s  peak {peak:.2f} GB  {text}", flush=True)

    curve.learn_all(STORE_DIR, place, args.sizes, args.draws, workers=args.workers, say=say)
    say("all trained")


if __name__ == "__main__":
    main()
