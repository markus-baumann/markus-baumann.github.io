"""Copy the published files from a checkout of eybmits/eybmits.github.io."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "docs"
HOST = "markus-baumann.github.io"
# Project sites are still hosted under the personal GitHub Pages account.
OLD_HOST = re.compile(r"eybmits\.github\.io(?!/(?:pomodoro-100x100|qrc-learning-platform|vibe-shuffle|qrc-dataset-profiler|cognitive-decision-tree)(?:/|\b))")
TEXT = {".html", ".xml", ".md", ".txt", ".webmanifest", ".css", ".js", ".json", ".svg"}


def publish(source):
    names = subprocess.check_output(["git", "-C", source, "ls-files", "-z"]).decode().split("\0")
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        stage = Path(tmp) / "docs"
        for name in filter(None, names):
            path = Path(name)
            if path.parts[0] in {"build", ".github"} or name == "CNAME":
                continue
            if any(part.startswith(".") for part in path.parts) and name != ".nojekyll":
                continue
            item = source / path
            if not item.is_file() or item.is_symlink() or not item.resolve().is_relative_to(source):
                raise ValueError(f"Unexpected source file {name}")
            dest = stage / path
            dest.parent.mkdir(exist_ok=True, parents=True)
            if item.suffix in TEXT:
                dest.write_text(OLD_HOST.sub(HOST, item.read_text(encoding="utf-8")), encoding="utf-8")
            else:
                shutil.copyfile(item, dest)
        (stage / ".nojekyll").touch()
        home = (stage / "index.html").read_text(encoding="utf-8")
        if f'https://{HOST}/' not in home or "Markus Baumann" not in home:
            raise ValueError("Missing homepage or unexpected website address")
        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)
        stage.rename(OUTPUT)


if __name__ == "__main__":
    publish(Path(sys.argv[1]).resolve())
