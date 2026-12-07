"""Astral Age Sprint: One Minute of Star Magic.

Entry program for make.fun. It copies the sheet of stills from this
entry's own video (keyframes.jpg, made from video.mp4 with the commands
in RULES.txt) to the output directory as entry.png and prints its path.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    # The harness passes the output directory in the environment; never
    # assume a fixed path, so a grader-like run from anywhere works.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "keyframes.jpg"), out)
    print(out)


if __name__ == "__main__":
    main()
