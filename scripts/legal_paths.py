"""Shared path resolution: plugin files versus user data.

In an installed plugin CLAUDE_PROJECT_DIR is the audited project of the user, never the plugin.
Plugin files are therefore located from this file, and user data (the audit archive) never gets
created inside the versioned plugin cache, which is replaced on every update.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Mapping

PLUGIN_ROOT_ENV = "LEGAL_AUDIT_PLUGIN_ROOT"  # tests and manual override only
HOME_OVERRIDE_ENV = "LEGAL_AUDIT_HOME"
PLUGIN_DATA_ENV = "CLAUDE_PLUGIN_DATA"
FALLBACK_DIRNAME = ".legal-audit-de"
AUDITS_DIRNAME = "audits"
# KB files that only help to find articles (relative to knowledge/): no legal statements, so never stale.
NAVIGATION_FILES = frozenset({"INDEX.md", "en/SUMMARY.md"})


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
    slash commands usually end up in the home directory.
    """
    env = os.environ if env is None else env
    if env.get(HOME_OVERRIDE_ENV):
        return Path(env[HOME_OVERRIDE_ENV]).expanduser() / AUDITS_DIRNAME
    in_clone = plugin_root(env) / AUDITS_DIRNAME
    if in_clone.is_dir():
        return in_clone
    if env.get(PLUGIN_DATA_ENV):
        return Path(env[PLUGIN_DATA_ENV]) / AUDITS_DIRNAME
    return Path.home() / FALLBACK_DIRNAME / AUDITS_DIRNAME
