"""First Shift, version 1: concentration.

Composition cluster: sleepy focus. A tiny owl barista in a cafe
apron, one eye half-shut and feathers ruffled, leans over a big
ceramic mug with its tongue tip out in concentration, pouring a thin
wobbly stream of steamed milk. The heart forming on the coffee is
already drifting crooked, and the owl is far too sleepy to notice.

The picture ships in this repository as entry.png (1024x1024, under
1 MiB); this program writes it to the output directory unchanged, so
the judged pixels are exactly the composed ones and every run is
deterministic. Two composed versions are committed as successive
revisions, the stronger one last.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), path)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
