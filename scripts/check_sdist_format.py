"""Reject non-PAX-compatible tar headers before publishing source distributions."""

import argparse
import gzip
import tarfile
from pathlib import Path


def check_archive(path: Path) -> None:
    """Inspect physical headers, including extensions hidden by tarfile iteration."""
    allowed_types = {
        tarfile.REGTYPE,
        tarfile.AREGTYPE,
        tarfile.DIRTYPE,
        tarfile.SYMTYPE,
        tarfile.LNKTYPE,
        tarfile.XHDTYPE,
        tarfile.XGLTYPE,
    }
    with gzip.open(path, "rb") as archive:
        count = 0
        while True:
            header = archive.read(tarfile.BLOCKSIZE)
            if len(header) != tarfile.BLOCKSIZE:
                raise ValueError(f"{path}: truncated tar header")
            if header == bytes(tarfile.BLOCKSIZE):
                if not count:
                    raise ValueError(f"{path}: empty source distribution")
                if archive.read(tarfile.BLOCKSIZE) != bytes(tarfile.BLOCKSIZE):
                    raise ValueError(f"{path}: incomplete tar end marker")
                return
            # PAX extends POSIX ustar; GNU headers have a different magic/version.
            if header[257:265] != tarfile.POSIX_MAGIC:
                raise ValueError(f"{path}: non-PAX-compatible tar header at byte {archive.tell() - 512}")
            member = tarfile.TarInfo.frombuf(header, "utf-8", "surrogateescape")
            if member.type not in allowed_types:
                raise ValueError(f"{path}: unsupported tar member type {member.type!r} ({member.name})")
            remaining = (member.size + tarfile.BLOCKSIZE - 1) // tarfile.BLOCKSIZE * tarfile.BLOCKSIZE
            while remaining:
                block = archive.read(min(remaining, 65536))
                if not block:
                    raise ValueError(f"{path}: truncated tar member {member.name}")
                remaining -= len(block)
            count += 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="+", type=Path)
    args = parser.parse_args()
    for path in args.archives:
        try:
            check_archive(path)
        except (OSError, EOFError, ValueError, tarfile.TarError) as exc:
            parser.exit(1, f"{exc}\n")
        print(f"PAX-compatible: {path}")


if __name__ == "__main__":
    main()
