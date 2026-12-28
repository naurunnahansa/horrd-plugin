"""Reproduce the small Godot test project from the repository root with Python 3."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo

root = Path(__file__).resolve().parent.parent
target = root / "docs" / "godot-workbench.zip"
files = {
    "project.godot": b"config_version=5\n",
    "check_workbench.gd": (root / "examples/check_workbench.gd").read_bytes(),
    "workbench-collision.tscn": (root / "examples/workbench-collision.tscn").read_bytes(),
    "LICENSE": (root / "LICENSE").read_bytes(),
    "README.txt": b"""Godot 4 workbench collision test

Open a terminal in this folder. Run this command with Godot 4.8 on your PATH.

godot --headless --script check_workbench.gd

Expect 10 sweeps, 0 failures. The script checks the collision scene offline.
No model download is necessary. This is a command-line test with no main scene.

To load the optional CC0 workbench, download its GLB from
https://horrd.com/asset/universal-home-961-collection39-cc0

godot --headless --script check_workbench.gd -- "/absolute/path/to/workbench.glb"

The original GLB has 93 mesh instances. The script checks that count and
runs the sweeps against the supplied collider. It does not fit new models.

Workshop layout and models
https://horrd.com/godot/

Walkthrough and source
https://github.com/naurunnahansa/horrd-plugin/blob/main/examples/godot-workbench.md
"""
}

if __name__ == "__main__":
    with ZipFile(target, "w") as archive:
        for name, content in files.items():
            entry = ZipInfo("workbench/" + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content)
    print(target)
