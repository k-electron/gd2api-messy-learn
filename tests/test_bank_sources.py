"""The generated phrase files are what tools/bank makes of its sources: nobody edits only the result."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
BANK = ROOT / "data/source/bank"
AGAIN = "Edit the sources in tools/bank and build again (tools/bank/README.md)"


@pytest.mark.parametrize("name", ["advice", "delivery"])
def test_a_generated_file_is_what_its_sources_give(name, tmp_path):
    made = tmp_path / f"{name}.jsonl"
    subprocess.run([sys.executable, ROOT / f"tools/bank/build_{name}.py", made], cwd=ROOT, check=True, capture_output=True)
    assert made.read_text("utf-8") == (BANK / made.name).read_text("utf-8"), AGAIN


def test_the_questions_about_other_products_are_what_their_sources_give(tmp_path):
    there = tmp_path / "data/source/bank"
    shutil.copytree(BANK, there)
    for name in ("side", "answers"):
        (there / f"{name}.jsonl").unlink()
    subprocess.run([sys.executable, ROOT / "tools/bank/side/build_side.py"], cwd=tmp_path, check=True, capture_output=True, env={"PYTHONPATH": str(ROOT)})
    for name in ("side", "answers"):
        assert (there / f"{name}.jsonl").read_text("utf-8") == (BANK / f"{name}.jsonl").read_text("utf-8"), AGAIN
