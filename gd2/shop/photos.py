"""Simulated amateur photos: hidden `Scene`s in, opaque JPEG files out.

The pictures are drawn in the headless Chromium that comes with Playwright, by the three.js page in `photos/`. This module checks the
scenes, shares them out to a few browsers and writes the files. `docs/photos.md` lists what a scene may ask for.

    python -m gd2.shop.photos --demo out/     # one picture of everything that can be drawn, and a contact sheet
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import queue
import re
import shutil
import subprocess
import threading
from collections.abc import Iterable, Sequence
from functools import cache
from pathlib import Path

from PIL import Image, ImageDraw

from gd2.shop.types import Scene

HERE = Path(__file__).with_suffix("")
MAX_BYTES = 120_000
SHOWS = ("defect", "circumstance", "fine", "useless")

SOFT = ("top", "pants", "dress", "coat", "hat", "glove", "towel", "bed_linen", "pillow", "rug")
ZIPPED = ("coat", "boot", "bag", "suitcase", "backpack", "tent")
PRINTED = ("box_pack", "pouch", "bag_of_food", "book", "board_game", "building_set", "stationery", "diaper", "other")
FAMILIES = tuple("""shoe boot top pants dress coat hat glove jewelry watch bag suitcase bed_linen pillow towel pan pot baking_tin kettle
    coffee_machine blender appliance_box vacuum chair table shelf sofa lamp decor rug storage_box phone_case cable headphones speaker screen
    camera controller keyboard gadget toy plush building_set board_game book stationery instrument paint_craft bottle jar tube box_pack
    pouch can bag_of_food dog_bed dog_toy leash cat_tree cat_litter aquarium cage tool power_tool hose planter grill tent backpack bike_part
    ball racket dumbbell mat swim fishing_rod golf stroller car_seat crib baby_bottle diaper mobility_aid other""".split())
_ANY = ("wrong_item", "colour_off", "size_off", "crushed_box")
_LOOSE = ("appliance_box", "backpack", "bag", "bike_part", "blender", "cage", "camera", "car_seat", "cat_tree", "chair", "controller", "crib",
          "fishing_rod", "gadget", "golf", "grill", "headphones", "hose", "instrument", "jewelry", "kettle", "keyboard", "lamp", "leash",
          "mobility_aid", "pan", "plush", "pot", "screen", "shelf", "sofa", "speaker", "stroller", "suitcase", "swim", "table", "tool", "toy",
          "vacuum", "watch")
_MISSING = _LOOSE + ("shoe", "boot", "glove", "coffee_machine", "storage_box", "board_game", "stationery", "paint_craft", "bottle", "jar", "tube",
                     "cat_litter", "power_tool", "dumbbell", "baby_bottle")
DEFECTS: dict[str, tuple[str, ...]] = {
    "crack": tuple("""suitcase pan pot kettle coffee_machine blender appliance_box chair table shelf decor storage_box phone_case speaker screen
        camera controller keyboard gadget toy instrument bottle jar aquarium cat_litter power_tool planter grill lamp watch
        baby_bottle""".split()),
    "dent": tuple("suitcase pan pot kettle coffee_machine blender appliance_box can grill speaker shelf power_tool".split()),
    "scratch": tuple("""suitcase pan pot kettle coffee_machine appliance_box chair table shelf storage_box phone_case speaker screen camera
        controller gadget toy instrument watch bag grill power_tool headphones""".split()),
    "stain": (*SOFT, *PRINTED, *"sofa bag backpack plush dog_bed stroller car_seat mat shoe tent".split()),
    "tear": (*SOFT, *PRINTED, *"sofa bag backpack plush dog_bed stroller car_seat tent".split()),
    "loose_part": _LOOSE,
    "missing_part": _MISSING,
    "leak": tuple("bottle jar tube can pouch kettle coffee_machine blender aquarium planter baby_bottle paint_craft".split()),
    "dead": tuple("lamp coffee_machine appliance_box speaker screen controller gadget".split()),
    "bent": tuple("""baking_tin pan shelf racket golf tool fishing_rod cage bike_part mobility_aid keyboard phone_case suitcase stroller
        chair""".split()),
    "wrong_item": FAMILIES,
    "peeling": tuple("pan bag chair table shelf sofa baking_tin suitcase storage_box phone_case toy watch ball boot grill headphones".split()),
    "broken_zip": ZIPPED,
    "frayed": tuple("cable leash hose lamp speaker towel rug pillow bed_linen top coat hat glove dog_bed backpack plush".split()),
    "crushed_box": FAMILIES,
    "mold": tuple("box_pack pouch bag_of_food planter jar bed_linen pillow towel shoe boot bag book storage_box rug backpack tent".split()),
    "colour_off": FAMILIES,
    "size_off": FAMILIES,
}
CIRCUMSTANCES = tuple("""foot_bulge heel_gap short_sleeve hem_drag hand_scale red_arm red_wrist hob_symbol tape_door crowded_room full_counter
    bare_wall outlet_strip router_far tv_ports chewed_corner shredded_toy dog_too_big cat_turned_away stiff_hands back_brace wrist_splint
    loose_parts two_boxes tag_tucked""".split())
USELESS = ("", "parcel", "blur", "floor", "finger")
PARAMS = {"family": str, "hex": str, "title": str, "hint": str, "skin": int, "actual_hex": str, "got_family": str, "got_hex": str, "got_title": str,
          "listed": int, "measured": int, "inches": int, "sizes": list, "price": (int, float), "sleeve": (int, float)}
_HEX = re.compile(r"#[0-9a-fA-F]{6}")


def defects_for(family: str) -> tuple[str, ...]:
    """The defect subjects that can be shown on a product of this family."""
    return tuple(kind for kind, families in DEFECTS.items() if family in families)


def validate(scene: Scene) -> None:
    """Raises ValueError with the first thing that cannot be drawn."""
    p, where = scene.params, f"scene {scene.photo_id!r}"

    def need(ok: bool, what: str) -> None:
        if not ok:
            raise ValueError(f"{where}: {what}")

    need(bool(re.fullmatch(r"[A-Za-z0-9_-]{1,64}", scene.photo_id)), "photo_id must be a plain file name")
    need(scene.shows in SHOWS, f"unknown shows {scene.shows!r}")
    need(0 <= scene.quality <= 1, "quality must lie in 0..1")
    need(not (extra := set(p) - set(PARAMS)), f"unknown params {sorted(extra)}")
    for key, value in p.items():
        need(isinstance(value, PARAMS[key]) and not isinstance(value, bool), f"param {key} has the wrong type")
    for key in ("family", "got_family"):
        need(key not in p and key != "family" or p.get(key) in FAMILIES, f"unknown {key} {p.get(key)!r}")
    for key in ("hex", "actual_hex", "got_hex"):
        need(key not in p and key != "hex" or bool(_HEX.fullmatch(p.get(key, ""))), f"{key} must look like #a1b2c3")
    need(0 <= p.get("skin", 0) <= 4, "skin must lie in 0..4")
    need(18 <= p.get("inches", 27) <= 60, "inches must lie in 18..60")
    need(len(p.get("sizes", "12")) in (2, 3), "sizes needs two or three entries")
    if scene.shows == "defect":
        need(scene.subject in DEFECTS, f"unknown defect {scene.subject!r}")
        need(p["family"] in DEFECTS[scene.subject], f"{scene.subject} cannot be shown on {p['family']}: {defects_for(p['family'])}")
    elif scene.shows == "circumstance":
        need(scene.subject in CIRCUMSTANCES, f"unknown circumstance picture {scene.subject!r}")
    else:
        need(scene.subject in (USELESS if scene.shows == "useless" else ("",)), f"unexpected subject {scene.subject!r}")


@cache
def _node_path() -> str | None:
    """Where Playwright for node lives, or None when photos cannot be rendered here."""
    if not shutil.which("node"):
        return None
    roots = [os.environ.get("NODE_PATH", "")]
    if npm := shutil.which("npm"):
        roots.append(subprocess.run([npm, "root", "-g"], capture_output=True, text=True).stdout.strip())
    for root in filter(None, roots):
        probe = "const fs=require('fs');process.exit(fs.existsSync(require('playwright').chromium.executablePath())?0:1)"
        if subprocess.run(["node", "-e", probe], env={**os.environ, "NODE_PATH": root}, capture_output=True).returncode == 0:
            return root
    return None


def available() -> bool:
    return _node_path() is not None


def _spec(s: Scene) -> dict:
    p = dict(s.params)
    return {"photo_id": s.photo_id, "sku": s.sku, "family": p.pop("family"), "hex": p.pop("hex").lower(), "title": p.pop("title", ""),
            "colour": s.colour, "shows": s.shows, "subject": s.subject, "seed": s.seed, "quality": s.quality, "params": p}


def _save(jpeg: bytes, path: Path, quality: float) -> None:
    """Compresses once more, as messengers do, and writes pixels only: no EXIF, no comment, no colour profile."""
    with Image.open(io.BytesIO(jpeg)) as im:
        pixels = Image.frombytes("RGB", im.size, im.convert("RGB").tobytes())
    q = round(68 + 12 * quality)
    while True:
        out = io.BytesIO()
        pixels.save(out, "JPEG", quality=q, optimize=True)
        if out.tell() <= MAX_BYTES or q <= 40:
            break
        q -= 6
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(out.getvalue())
    tmp.replace(path)


def _browser(todo: queue.Queue, out_dir: Path, errors: list[str]) -> None:
    """Feeds one headless Chromium until no scene is left."""
    proc = subprocess.Popen(["node", str(HERE / "worker.cjs")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
                            env={**os.environ, "NODE_PATH": _node_path() or ""})
    try:
        while True:
            try:
                scene = todo.get_nowait()
            except queue.Empty:
                break
            try:
                proc.stdin.write(json.dumps(_spec(scene)) + "\n")
                proc.stdin.flush()
                line = proc.stdout.readline()
            except BrokenPipeError:
                line = ""
            if not line:
                errors.append(f"{scene.photo_id}: the browser stopped")
                break
            answer = json.loads(line)
            if "error" in answer:
                errors.append(f"{scene.photo_id}: {answer['error']}")
            else:
                _save(base64.b64decode(answer["jpeg"]), out_dir / f"{scene.photo_id}.jpg", scene.quality)
    finally:
        try:
            proc.stdin.close()
            proc.wait(20)
        except (BrokenPipeError, subprocess.TimeoutExpired):
            proc.kill()


def render(scenes: Iterable[Scene], out_dir: str | Path, workers: int = 3, resume: bool = False) -> list[Path]:
    """Writes `<photo_id>.jpg` for every scene and returns the paths in the order of the scenes.

    The same scene gives the same bytes, whatever else is in the list. With `resume`, files that exist are kept, so a long run can be
    continued; use it only when the scenes have not changed. Raises RuntimeError after the run if any photo failed."""
    scenes, out_dir = list(scenes), Path(out_dir)
    for scene in scenes:
        validate(scene)
    if len({s.photo_id for s in scenes}) != len(scenes):
        raise ValueError("photo_id must be unique")
    if not available():
        raise RuntimeError("photos need node with Playwright and its Chromium")
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = [out_dir / f"{s.photo_id}.jpg" for s in scenes]
    todo: queue.Queue = queue.Queue()
    for scene, path in zip(scenes, paths):
        if not (resume and path.exists()):
            todo.put(scene)
    errors: list[str] = []
    crew = [threading.Thread(target=_browser, args=(todo, out_dir, errors)) for _ in range(min(workers, todo.qsize()))]
    for t in crew:
        t.start()
    for t in crew:
        t.join()
    if errors or not todo.empty():
        raise RuntimeError(f"{len(errors)} photos failed, {todo.qsize()} not tried: " + "; ".join(errors[:5]))
    return paths


# ---------- demo ----------
_PALETTE = ("#7a2e3a", "#2f6f7c", "#d9b44a", "#e6e2d8", "#39424e", "#6f8f5f", "#b9502f", "#8d9aa6", "#6b4a32", "#34435c")
_FITS = {"foot_bulge": "shoe", "heel_gap": "shoe", "short_sleeve": "top", "hem_drag": "pants", "hand_scale": "controller", "red_arm": "top",
         "red_wrist": "jewelry", "hob_symbol": "pan", "tape_door": "sofa", "crowded_room": "sofa", "full_counter": "blender", "bare_wall": "shelf",
         "outlet_strip": "appliance_box", "router_far": "gadget", "tv_ports": "speaker", "chewed_corner": "toy", "shredded_toy": "dog_toy",
         "dog_too_big": "dog_bed", "cat_turned_away": "bag_of_food", "stiff_hands": "jar", "back_brace": "table", "wrist_splint": "power_tool",
         "loose_parts": "shelf", "two_boxes": "shoe", "tag_tucked": "dress"}


def demo_scenes(seed: int = 1) -> list[Scene]:
    """Every family, every defect on two families, every circumstance, every useless kind."""
    def scene(name: str, family: str, shows: str, subject: str, i: int, quality: float = 0.8) -> Scene:
        params = {"family": family, "hex": _PALETTE[(i * 7 + seed) % len(_PALETTE)]}
        return Scene(name, f"demo-{i}", "", "", shows, subject, seed * 1000 + i, quality, params)

    out = [scene(f"fine-{f}", f, "fine", "", i) for i, f in enumerate(FAMILIES)]
    for i, (kind, families) in enumerate(DEFECTS.items()):
        for f in {families[(i * 5 + seed) % len(families)]: 0, families[(i * 11 + seed + 3) % len(families)]: 0}:
            out.append(scene(f"defect-{kind}-{f}", f, "defect", kind, len(out)))
    out += [scene(f"life-{s}", _FITS[s], "circumstance", s, 300 + i) for i, s in enumerate(CIRCUMSTANCES)]
    return out + [scene(f"useless-{k}", "kettle", "useless", k, 400 + i, 0.5) for i, k in enumerate(USELESS[1:])]


def contact_sheet(paths: Sequence[Path], out: Path, columns: int = 10, width: int = 300) -> Path:
    tall = int(width * 0.8)
    rows = -(-len(paths) // columns)
    sheet = Image.new("RGB", (columns * width, rows * tall), "white")
    pen = ImageDraw.Draw(sheet)
    for k, path in enumerate(paths):
        x, y = k % columns * width, k // columns * tall
        with Image.open(path) as im:
            im.thumbnail((width - 6, tall - 18))
            sheet.paste(im, (x, y + 14))
        pen.text((x + 2, y + 1), path.stem, fill="black")
    sheet.save(out, quality=82)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--demo", metavar="DIR", required=True, help="render one of everything into DIR, with sheet.jpg")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    paths = render(demo_scenes(args.seed), args.demo, args.workers)
    print(contact_sheet(paths, Path(args.demo) / "sheet.jpg"))


if __name__ == "__main__":
    main()
