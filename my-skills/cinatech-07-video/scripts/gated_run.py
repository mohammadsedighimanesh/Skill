"""The only door to video generation for a CinaTech episode, whatever the model (Vivix, H3, VACE, Higgsfield ...).

  python -B gated_run.py EPISODE -- <the generation command and its arguments>
  python -B gated_run.py EPISODE --check      only the gate, no command

It runs episode_audit.py --before-video. A non-zero result stops here and the command is never started.
"""
import subprocess, sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[2] / "cinatech-tool-state" / "scripts" / "episode_audit.py"


def main():
    a = sys.argv[1:]
    if len(a)==4 and a[1]=="--ticket":
        return subprocess.run([sys.executable,"-B",str(Path(__file__).with_name("take_ticket.py")),a[0],a[2],a[3]]).returncode
    if len(a) < 2 or (a[1] != "--check" and (a[1] != "--" or len(a) < 3)):
        print(__doc__)
        return 2
    # LOCAL_3D_HOLD: explicit provider commands only. No change to --check or local model runs.
    if a[1] == "--" and any("higgsfield" in Path(arg).name.casefold() for arg in a[2:]):
        print("BLOCKED: Higgsfield is paused for CinaTech. Prepare a local Blender model kit.")
        return 1
    rc = subprocess.run([sys.executable, "-B", str(AUDIT), a[0], "--before-video"]).returncode
    if rc:
        print(f"\nBLOCKED: the episode is not locked (exit {rc}). No video is generated.")
        return rc
    print("\nGATE PASS: stages 0 to 6 are locked.")
    return 0 if a[1] == "--check" else subprocess.run(a[2:]).returncode


if __name__ == "__main__":
    sys.exit(main())
