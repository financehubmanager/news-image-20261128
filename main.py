#!/usr/bin/env python3
"""Entry program for make.fun's "Sum up 28 November's world news in
one image" bounty (news-image-20261128).

The image is pre-rendered (see render.py) and shipped in this
repository as entry.png, because the grading sandbox has no network:
all news facts are baked into the image at build time. This program
only copies it to the output directory, deterministically.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    # Plain byte copy: no timestamps, no randomness, no rendering at
    # run time, so the two grading runs produce identical bytes.
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "entry.png"), out)
    # The grader collects outputs as another user: leave the file
    # world-readable whatever this shell's umask is. (Do NOT chmod the
    # output directory itself: the grader runs as uid 65534 and /output
    # is not owned by it, so chmod on the directory raises
    # PermissionError and the run exits 1 -- that is what rejected
    # submission round 1. The file we just created is ours, so chmod
    # on it always succeeds.)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
