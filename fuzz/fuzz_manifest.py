
import sys
import tempfile
from pathlib import Path

import atheris

with atheris.instrument_imports():
    from multiapp.manager import read_manifest


TEMP_DIR = tempfile.TemporaryDirectory(prefix="multiapp-fuzz-")
TARGET = Path(TEMP_DIR.name) / "fuzz_input.py"


def TestOneInput(data: bytes) -> None:
    try:
        TARGET.write_bytes(data)
        read_manifest(TARGET)
    except ValueError:
        # Invalid manifests are expected.
        pass


if __name__ == "__main__":
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
