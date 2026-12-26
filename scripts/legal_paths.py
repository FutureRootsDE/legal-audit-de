"""Shared path resolution: plugin files versus user data.

In an installed plugin CLAUDE_PROJECT_DIR is the audited project of the user, never the plugin.
Plugin files are therefore located from this file, and user data (the audit archive) never gets
created inside the versioned plugin cache, which is replaced on every update.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Mapping

PLUGIN_ROOT_ENV = "LEGAL_AUDIT_PLUGIN_ROOT"  # tests and manual override only
HOME_OVERRIDE_ENV = "LEGAL_AUDIT_HOME"
PLUGIN_DATA_ENV = "CLAUDE_PLUGIN_DATA"
FALLBACK_DIRNAME = ".legal-audit-de"
AUDITS_DIRNAME = "audits"
# KB files that only help to find articles (relative to knowledge/): no legal statements, so never stale.
NAVIGATION_FILES = frozenset({"INDEX.md", "en/SUMMARY.md"})


class ArchiveUnavailable(RuntimeError):
    """The archive folder cannot be determined; the message is meant for the user."""


def _own_archive_home(value: str) -> Path | None:
    """LEGAL_AUDIT_HOME if absolute. A relative path would put the archive into the audited project."""
    try:
        path = Path(value).expanduser()
    except RuntimeError:  # "~" without a home directory
        path = Path(value)
    if path.is_absolute():
        return path
    print(f"WARNUNG: {HOME_OVERRIDE_ENV} ist kein absoluter Pfad und wird ignoriert: {value}", file=sys.stderr)
    return None


def plugin_root(env: Mapping[str, str] | None = None) -> Path:
    """Directory that holds scripts/, knowledge/ and templates/. Ignores CLAUDE_PROJECT_DIR."""
    env = os.environ if env is None else env
    if env.get(PLUGIN_ROOT_ENV):
        return Path(env[PLUGIN_ROOT_ENV]).expanduser()
    return Path(__file__).resolve().parents[1]


def audits_dir(env: Mapping[str, str] | None = None) -> Path:
    """Shadow archive of past audits (user data). Only resolves the path, never creates it.

    Order: override, archive that already exists in a clone, plugin data, home directory.
    Claude Code does not export CLAUDE_PLUGIN_DATA to commands run through the Bash tool, so
    slash commands usually end up in the home directory. Call it only when the archive is needed:
    it raises ArchiveUnavailable if there is no home directory to fall back to.
    """
    env = os.environ if env is None else env
    override = _own_archive_home(env[HOME_OVERRIDE_ENV]) if env.get(HOME_OVERRIDE_ENV) else None
    if override:
        return override / AUDITS_DIRNAME
    in_clone = plugin_root(env) / AUDITS_DIRNAME
    if in_clone.is_dir():
        return in_clone
    if env.get(PLUGIN_DATA_ENV):
        return Path(env[PLUGIN_DATA_ENV]) / AUDITS_DIRNAME
    try:
        return Path.home() / FALLBACK_DIRNAME / AUDITS_DIRNAME
    except RuntimeError as error:
        raise ArchiveUnavailable("Kein Benutzerordner gefunden, Audit-Archiv nicht bestimmbar. "
                                 f"{HOME_OVERRIDE_ENV} auf einen absoluten Pfad setzen.") from error
