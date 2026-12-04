"""Cache a decoder's output between builds, keyed by the input's version.

A catalogue file does not change between builds, so its decoded table does not
change either. This module keeps the decoded output under ``graph/.cache`` (which
git ignores) and hands it back on a later build, so a multi-gigabyte document is
decoded once rather than on every build. The key is the input file's version - its
resolved path, size and modification time - so replacing a source (a new release,
an edited file) yields a new key and a fresh decode, and no stale table is reused.

The cache lives with the project rather than in the system temporary directory so
it survives a reboot and is easy to clear (``rm -rf graph/.cache``).
"""

from __future__ import annotations

import hashlib
import os
from collections.abc import Callable
from pathlib import Path

# graph/project/modules/cache.py -> graph/.cache
CACHE_ROOT = Path(__file__).resolve().parents[2] / ".cache"


def version_fingerprint(path: str | Path) -> str:
    """The input's version: its resolved path, size and modification time.

    Reading the file's bytes would be as expensive as decoding it; its size and
    modification time change whenever it is replaced, which is the version change
    the cache needs to notice.
    """
    file = Path(path)
    stat = file.stat()
    material = f"{file.resolve()}\x00{stat.st_size}\x00{stat.st_mtime_ns}"
    return hashlib.sha256(material.encode()).hexdigest()[:24]


def cached_output(
    component: str,
    source: str | Path,
    member: str = "",
    *parts: object,
    suffix: str = ".tsv",
) -> Path:
    """A stable path for one decoder's output, unique to its input version and options.

    ``component`` names the decoder, ``source`` its input file and ``member`` the
    archive member it reads; ``parts`` are any further options that change the
    decoded bytes (the declared columns, the element, the patterns). The path is
    the same on every build while the input's version and the options are the same.
    """
    material = "\x1f".join(
        [component, version_fingerprint(source), str(member), *(str(p) for p in parts)]
    )
    key = hashlib.sha256(material.encode()).hexdigest()[:24]
    directory = CACHE_ROOT / component
    directory.mkdir(parents=True, exist_ok=True)
    return directory / f"{key}{suffix}"


def materialise(path: Path, produce: Callable[[Path], None]) -> Path:
    """Return the cached file, or decode into it once and return it.

    ``produce`` receives a scratch path and writes the decoded output there; the
    scratch file is moved into place in one step, so a build that fails midway
    leaves no half-written table and two concurrent builds race harmlessly.
    """
    if path.exists() and path.stat().st_size > 0:
        return path
    scratch = path.with_name(path.name + ".part")
    produce(scratch)
    os.replace(scratch, path)
    return path


def clear() -> None:
    """Remove every cached table."""
    import shutil

    shutil.rmtree(CACHE_ROOT, ignore_errors=True)


__all__ = [
    "CACHE_ROOT",
    "cached_output",
    "clear",
    "materialise",
    "version_fingerprint",
]
