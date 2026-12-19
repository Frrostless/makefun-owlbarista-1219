"""First Shift, version 2: asleep at the pour (champion).

Composition cluster: nodded off mid-pour. A tiny owl barista in a
cafe apron has fallen asleep standing up, cheek resting on one
wing, eyes fully shut, yet its other wing keeps pouring steamed
milk into the big ceramic mug. The latte heart has come out
hilariously crooked with a droopy lobe, and one drip escapes over
the rim: the coffee is awake even if the barista is not.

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
