"""Build only from a named git object, never the working tree."""

import argparse, json, subprocess, sys, tarfile, tempfile
from pathlib import Path
from lab import game, load, digest


def receipt(spec):
    if spec.get("campaignTrials"):
        return dict(engine=spec["engine"], adapter=digest(Path("campaign_trials.py")), hooks=digest(Path("lab.py")))
    if spec.get("nativePressure"):
        return dict(engine=spec["engine"], adapter=digest(Path("pressure.py")), hooks=digest(Path("lab.py")))
    return dict(
        engine=spec["engine"],
        adapter=digest(Path("adapter/Frontier.cs")),
        hooks=digest(Path("adapter/prepare.py")),
    )


def build(checkout, spec, openic2=False):
    from openic2 import REV

    destination = game.parent / "open" if openic2 else game
    revision = REV if openic2 else spec["engine"]
    game.parent.mkdir(exist_ok=True)
    if destination.exists():
        raise FileExistsError(f"Move {destination} aside first.")
    with tempfile.TemporaryDirectory(dir=game.parent) as tmp:
        source = Path(tmp) / "game"
        source.mkdir()
        archive = Path(tmp) / "source.tar"
        subprocess.run(
            [
                "git",
                "-C",
                str(checkout),
                "archive",
                revision,
                "-o",
                str(archive.resolve()),
            ],
            check=True,
        )
        with tarfile.open(archive) as tar:
            tar.extractall(source, filter="data")
        if openic2:
            subprocess.run(
                [
                    "dotnet",
                    "build",
                    "src/OpenIC2.Trial",
                    "-c",
                    "Release",
                    "-o",
                    "bin",
                    "-v",
                    "q",
                ],
                cwd=source,
                check=True,
            )
            (source / "revision").write_text(revision)
            source.rename(destination)
            return
        if spec.get("nativePressure") or spec.get("campaignTrials"):
            tree = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", revision + ":data"], text=True).strip()
            if tree != spec["dataTree"]:
                raise ValueError("Unexpected game data")
        else:
            subprocess.run([sys.executable, "adapter/prepare.py", str(source)], check=True)
        subprocess.run(
            [
                "dotnet",
                "build",
                "tools/Experiments",
                "-c",
                "Release",
                "-o",
                "rendered/lab",
                "-v",
                "q",
            ],
            cwd=source,
            check=True,
        )
        (source / "receipt.json").write_text(json.dumps(receipt(spec)))
        source.rename(game)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--openic2", action="store_true")
    p.add_argument("checkout", type=Path)
    p.add_argument("--experiment", type=Path, default=Path("experiments/frontier.json"))
    a = p.parse_args()
    build(a.checkout, load(a.experiment), a.openic2)
