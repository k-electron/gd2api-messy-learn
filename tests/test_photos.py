from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from dataclasses import replace

import pytest
from PIL import Image

from gd2.shop import photos
from gd2.shop.types import Scene


def scene(**over) -> Scene:
    params = {"family": "pan", "hex": "#7a2e3a", "title": "Induction-Ready Nonstick Pan"} | over.pop("params", {})
    return replace(Scene("PABC234", "SKU-1", "Cookware", "red", "defect", "dent", 7, 0.8), params=params, **over)


def test_everything_in_the_demo_is_valid():
    scenes = photos.demo_scenes()
    for s in scenes:
        photos.validate(s)
    assert {s.params["family"] for s in scenes} >= set(photos.FAMILIES)
    assert {s.subject for s in scenes if s.shows == "defect"} == set(photos.DEFECTS)
    assert {s.subject for s in scenes if s.shows == "circumstance"} == set(photos.CIRCUMSTANCES)
    assert len({s.photo_id for s in scenes}) == len(scenes)


def test_the_page_draws_the_families_and_subjects_we_accept():
    builders = "\n".join((photos.HERE / f).read_text() for f in ("wear.js", "home.js", "misc.js"))
    life = (photos.HERE / "life.js").read_text()
    assert [f for f in photos.FAMILIES if f"{f}: (c" not in builders] == []
    assert [s for s in photos.CIRCUMSTANCES if f"{s}: (spec" not in life] == []


@pytest.mark.parametrize("over", [
    {"params": {"family": "spaceship"}}, {"params": {"hex": "red"}}, {"params": {"colour": "red"}}, {"params": {"skin": 9}}, {"params": {"inches": "27"}},
    {"params": {"got_family": "ufo"}}, {"subject": "haunted"}, {"shows": "circumstance"}, {"shows": "selfie"}, {"shows": "fine"}, {"quality": 1.5},
    {"photo_id": "../x"}, {"params": {"sizes": ["8"]}},
])  # fmt: skip
def test_bad_scenes_are_refused(over):
    with pytest.raises(ValueError):
        photos.validate(scene(**over))


def ask_title_rules(calls: list[str]):
    node = shutil.which("node")
    if not node:
        pytest.skip("no node here")
    code = (photos.HERE / "title.js").read_text() + f"\nconsole.log(JSON.stringify([{', '.join(calls)}]))"
    done = subprocess.run([node, "--input-type=module", "-"], input=code, capture_output=True, text=True, check=True, timeout=60)
    return json.loads(done.stdout)


def test_numbers_in_a_picture_come_from_the_listing():
    asked = {
        "quantity('Weighted Blanket, 15 lb')": "15 LB", "quantity('Adjustable Dumbbells, 5-52 lb, Pair')": "5-52 LB", "quantity('Body Wash, 3 x 22 oz')": "3 X 22 OZ",
        "quantity('Velvet Sofa')": "", "setCount('Bath Towel Set, 6 Pieces')": 6, "setCount('Beam Wiper Blades, Pair')": 2, "setCount('Velvet Sofa')": None,
        "listedInches('Smartphone, 6.5 in, 128 GB')": 6.5, "listedInches('Area Rug, 5 x 7 ft')": 60, "listedInches('Paddle Board, 10 ft 6 in')": None,
        "listedInches('Cargo Shorts, 10 in Inseam')": None, "listedInches('TV Stand for up to 65 in')": None,
        "boxed('decor', 'Removable Peel-and-Stick Wallpaper, 33 sq ft')": True, "boxed('pan', 'Cast Iron Skillet, 12 in')": False,
    }  # fmt: skip
    assert dict(zip(asked, ask_title_rules(list(asked)))) == asked


def test_two_photos_cannot_share_a_name(tmp_path):
    with pytest.raises(ValueError, match="unique"):
        photos.render([scene(), scene()], tmp_path)


@pytest.fixture(scope="module")
def pictures(tmp_path_factory):
    if not photos.available():
        pytest.skip("no Chromium here")
    scenes = [scene(), scene(photo_id="PXYZ987", shows="circumstance", subject="hob_symbol"), scene(photo_id="PQQQ222", shows="useless", subject="", quality=0.1)]
    first, second = tmp_path_factory.mktemp("a"), tmp_path_factory.mktemp("b")
    return photos.render(scenes, first, workers=1), photos.render(scenes[::-1], second, workers=2)[::-1]


def test_the_same_scene_gives_the_same_bytes(pictures):
    first, second = ([hashlib.sha256(p.read_bytes()).hexdigest() for p in side] for side in pictures)
    assert first == second
    assert len(set(first)) == len(first)


def test_files_hold_pixels_only(pictures):
    for path in pictures[0]:
        with Image.open(path) as im:
            assert im.format == "JPEG" and sorted(im.size) == [768, 1024]
            assert not im.getexif() and set(im.info) <= {"jfif", "jfif_version", "jfif_unit", "jfif_density", "progressive", "progression"}
        assert path.stat().st_size <= photos.MAX_BYTES and b"\xff\xfe" not in path.read_bytes()[:200]


def test_a_failure_is_named_and_the_rest_goes_on(tmp_path, monkeypatch):
    if not photos.available():
        pytest.skip("no Chromium here")
    ask, asked = photos._ask, []

    def flaky(proc, spec):
        asked.append(spec["photo_id"])
        if spec["photo_id"] == "BAD1":
            proc.kill()
            return None
        return {"error": "no such shape"} if spec["photo_id"] == "BAD2" else ask(proc, spec)

    monkeypatch.setattr(photos, "_ask", flaky)
    scenes = [scene(photo_id=n) for n in ("BAD1", "BAD2", "GOOD1", "GOOD2")]
    with pytest.raises(RuntimeError, match="2 photos failed, 0 not tried:\nBAD1: the browser stopped\nBAD2: no such shape"):
        photos.render(scenes, tmp_path, workers=1, draft=True)
    assert sorted(p.name for p in tmp_path.iterdir()) == ["GOOD1.jpg", "GOOD2.jpg"]
    asked.clear()
    with pytest.raises(RuntimeError):
        photos.render(scenes, tmp_path, workers=1, draft=True, resume=True)
    assert asked == ["BAD1", "BAD2"]
