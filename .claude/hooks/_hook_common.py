"""Shared helpers for the legal-audit-de hooks (plugin root, stdin, output, dedup)."""
from __future__ import annotations

import errno
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import time
from pathlib import Path

MARKER_DIR_NAME = "legal-audit-de"
MARKER_PREFIX = "hook-event-"
MARKER_SUFFIX = ".marker"
MARKER_NAME = re.compile(rf"{re.escape(MARKER_PREFIX)}[0-9a-f]{{64}}(\.\d+)?{re.escape(MARKER_SUFFIX)}")
MARKER_MAX_AGE_SECONDS = 24 * 60 * 60
# Double registrations fire in parallel. A later event with the same key (second
# compaction, repeated prompt) is a new event and has to load again.
DEDUP_WINDOW_SECONDS = 10


def plugin_root() -> Path:
    """Root of the plugin that ships this script, never the user's project.

    No override by environment variable: a project can set `env` in its settings and
    would then supply its own texts as knowledge base.
    """
    return Path(__file__).resolve().parents[2]


def use_utf8_streams() -> None:
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


def warn(message: str) -> None:
    print(f"[legal-audit-de] {message}", file=sys.stderr)


def read_event() -> dict:
    """Hook input from stdin; an empty dict when it is missing or invalid."""
    if sys.stdin is None or sys.stdin.isatty():
        return {}
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except ValueError as exc:  # includes JSONDecodeError and UnicodeDecodeError
        warn(f"Hook-Eingabe nicht lesbar: {exc}")
        return {}
    return data if isinstance(data, dict) else {}


def emit_context(event_name: str, context: str) -> None:
    out = {"hookSpecificOutput": {"hookEventName": event_name, "additionalContext": context}}
    print(json.dumps(out, ensure_ascii=False))


def _marker_directory() -> Path:
    """The private marker directory; OSError if it is a link or belongs to another user."""
    directory = Path(tempfile.gettempdir()) / MARKER_DIR_NAME
    directory.mkdir(mode=0o700, exist_ok=True)
    info = os.lstat(directory)  # never follows the link
    # Windows junctions are reparse points but no symlinks.
    is_reparse_point = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    if is_reparse_point or not stat.S_ISDIR(info.st_mode):
        raise OSError(errno.ENOTDIR, "Marker-Ordner ist eine Verknuepfung oder kein Verzeichnis")
    if hasattr(os, "getuid") and info.st_uid != os.getuid():
        raise PermissionError(errno.EACCES, "Marker-Ordner gehoert einem anderen Nutzer")
    return directory


def _remove_old_markers(directory: Path, now: float) -> None:
    with os.scandir(directory) as entries:
        for entry in entries:
            if not MARKER_NAME.fullmatch(entry.name):
                continue
            try:
                if now - entry.stat(follow_symlinks=False).st_mtime > MARKER_MAX_AGE_SECONDS:
                    os.unlink(entry.path)
            except OSError:
                continue  # another hook process was faster


def _create_exclusive(path: Path) -> bool:
    try:
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    except FileExistsError:
        return False
    return True


def claim_event(session_id: object, *key_parts: str) -> bool:
    """True if this process may print the output for the event.

    Atomic: of several parallel runs with the same key exactly one wins. Fails
    open: without a session id, without a trustworthy marker directory or on any
    file system error the hook loads normally.
    """
    if not isinstance(session_id, str) or not session_id:
        return True
    try:
        directory = _marker_directory()
        now = time.time()
        _remove_old_markers(directory, now)
        key = hashlib.sha256("\0".join((session_id, *key_parts)).encode("utf-8", "replace")).hexdigest()
        marker = directory / f"{MARKER_PREFIX}{key}{MARKER_SUFFIX}"
        if _create_exclusive(marker):
            return True
        info = marker.stat()
        if now - info.st_mtime <= DEDUP_WINDOW_SECONDS:
            return False
        # Expired marker: all parallel runs see the same mtime, one gets the takeover file.
        if not _create_exclusive(directory / f"{MARKER_PREFIX}{key}.{info.st_mtime_ns}{MARKER_SUFFIX}"):
            return False
        os.utime(marker)
        return True
    except OSError as exc:
        warn(f"Doppellauf-Schutz nicht verfuegbar: {exc}")
        return True
