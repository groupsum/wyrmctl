"""Exercise the publishing guard against physical tar formats."""

import io
import subprocess
import sys
import tarfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[4] / "scripts/check_sdist_format.py"


@pytest.mark.parametrize(
    ("archive_format", "expected"),
    [(tarfile.PAX_FORMAT, 0), (tarfile.USTAR_FORMAT, 0), (tarfile.GNU_FORMAT, 1)],
)
def test_sdist_guard(tmp_path: Path, archive_format: int, expected: int) -> None:
    path = tmp_path / "demo-0.1.0.tar.gz"
    data = b"content"
    with tarfile.open(path, "w:gz", format=archive_format) as archive:
        # A path that forces a PAX extension when using the PAX writer.
        name = "demo-0.1.0/" + "x" * 110 if archive_format != tarfile.USTAR_FORMAT else "demo-0.1.0/a"
        member = tarfile.TarInfo(name)
        member.size = len(data)
        archive.addfile(member, io.BytesIO(data))
    result = subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False)
    assert result.returncode == expected, result.stderr
    if expected:
        assert "non-PAX-compatible" in result.stderr
    else:
        assert "PAX-compatible" in result.stdout
