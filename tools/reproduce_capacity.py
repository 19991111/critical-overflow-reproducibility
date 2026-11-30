#!/usr/bin/env python3
"""Download and verify the capacity-planning paper's fixed release."""
import argparse
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

ARCHIVE_NAME = "nrl_reproducibility_package.zip"
ARCHIVE_SHA256 = "c9d1f49827b82801d3547ba0fd3e851d2979b54ab4fc3ad61664e932fe2eabb5"
ARCHIVE_URL = (
    "https://github.com/19991111/critical-overflow-reproducibility/releases/"
    f"download/capacity-planning-v2026.11/{ARCHIVE_NAME}"
)
CHECKS = (
    ("reproduce_checks.py",),
    ("scripts/verify_sprint_extensions.py", "--test-tamper"),
)


def prepare_archive(output, local_archive):
    with TemporaryDirectory(prefix="capacity-release-") as temp_dir:
        archive = Path(temp_dir) / ARCHIVE_NAME
        if local_archive is None:
            print(f"Downloading {ARCHIVE_NAME}", flush=True)
            with urlopen(ARCHIVE_URL, timeout=60) as response, archive.open("wb") as target:
                shutil.copyfileobj(response, target)
        else:
            shutil.copyfile(local_archive, archive)

        actual = sha256(archive.read_bytes()).hexdigest()
        if actual != ARCHIVE_SHA256:
            raise ValueError(f"Archive SHA-256 mismatch. Expected {ARCHIVE_SHA256}, got {actual}.")
        print(f"Verified SHA-256: {actual}", flush=True)

        output.mkdir(parents=True)
        with ZipFile(archive) as package:
            package.extractall(output)
    return output / Path(ARCHIVE_NAME).stem


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="New output directory.")
    parser.add_argument("--archive", type=Path, help="Use a local copy of the release ZIP.")
    parser.add_argument(
        "--prepare-only", action="store_true", help="Verify and extract the ZIP without running checks."
    )
    args = parser.parse_args()

    output = args.out.absolute()
    if output.exists() or output.is_symlink():
        parser.error(f"Choose a new output directory: {output}")
    try:
        package = prepare_archive(output, args.archive)
        print(f"Extracted package: {package}", flush=True)
        if not args.prepare_only:
            for command in CHECKS:
                subprocess.run([sys.executable, "-B", "-u", *command], cwd=package, check=True)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Capacity reproduction failed: {error}\n")


if __name__ == "__main__":
    main()
