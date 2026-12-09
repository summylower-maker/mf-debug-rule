"""Write the one-sentence debugging rule to the grader output path."""

import io
import os

CONFIG = {
    "entry_name": "entry.txt",
    "default_output_dir": "/output",
}


def source_path():
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, CONFIG["entry_name"])


def target_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or CONFIG["default_output_dir"]
    return os.path.join(folder, CONFIG["entry_name"])


def deliver():
    with io.open(source_path(), encoding="utf-8") as src:
        text = src.read()
    if not text.strip():
        raise ValueError("entry.txt is empty, nothing to submit")
    target = target_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with io.open(target, "w", encoding="utf-8") as dst:
        dst.write(text)


if __name__ == "__main__":
    deliver()
