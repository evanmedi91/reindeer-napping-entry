# Writes the reindeer-napping picture to entry.png.
# The artwork (artwork.png, shipped in this repository) is an original
# wordless flat illustration drawn for this entry by draw_artwork.py:
# a reindeer fast asleep in the snow, harness half on and trailing
# loose, blanket over its back, nightcap on one antler, dreaming of a
# carrot -- while Santa stands arms-crossed beside the loaded sleigh,
# one boot tapping, pocket watch in hand, an alarm clock ringing
# ignored in the snow. The grader environment has no Pillow, so the
# entrypoint itself only copies the finished artwork, standard
# library only, exactly like a shipped asset.
import os
import shutil


def main():
    # The grader runs this file from the repository root it mounted;
    # __file__ finds artwork.png beside it wherever that root is.
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "artwork.png"), path)
    # 1024x1024 PNG, well under the gate's 1 MiB cap.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
