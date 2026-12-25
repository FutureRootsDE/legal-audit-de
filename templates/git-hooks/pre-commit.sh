#!/usr/bin/env bash
# Pre-Commit-Hook: warnt, wenn rechts-relevante Dateien ohne vorheriges Re-Audit geaendert werden.
#
# Installation im Zielprojekt:
#   cp templates/git-hooks/pre-commit.sh <zielprojekt>/.git/hooks/pre-commit
#   chmod +x <zielprojekt>/.git/hooks/pre-commit
#
# Oder als Husky-Hook (empfohlen fuer Teams):
#   .husky/pre-commit → bash <pfad-zu-diesem-skript>
#
# Verhalten:
#   - Prueft, ob gestagte Dateien rechtlich sensibel sind (Impressum, DSE, AGB, Tracking-Scripts, AVV-Konfig)
#   - Wenn ja + docs/legal-audit/LegalAudit.md aelter als Standard-Frist (30 Tage): WARNUNG
#   - User kann weiterhin committen (non-blocking), aber wird erinnert
#
# Konfiguration per Env-Vars:
#   LEGAL_AUDIT_MAX_AGE_DAYS   (default: 30)
#   LEGAL_AUDIT_STRICT         (wenn "1": blockt Commit bei veraltetem Audit)

set -euo pipefail

MAX_AGE_DAYS="${LEGAL_AUDIT_MAX_AGE_DAYS:-30}"
STRICT="${LEGAL_AUDIT_STRICT:-0}"

# Patterns fuer rechts-relevante Dateien
SENSITIVE_PATTERNS=(
  # Pflicht-Texte
  "datenschutz"
  "privacy"
  "impressum"
  "imprint"
  "agb"
  "terms"
  "widerruf"
  "cookie"
  "consent"

  # Tracking-/Analytics-Integration
  "google-analytics"
  "gtm"
  "google-tag-manager"
  "meta-pixel"
  "facebook-pixel"
  "posthog"
  "hotjar"
  "segment"
  "plausible"
  "matomo"

  # Auth / User-Daten
  "auth"
  "user-profile"
  "account-deletion"
  "account-delete"

  # AVV / DPA
  "avv"
  "dpa"
  "subprocessor"
)

# Layouts / Root-Komponenten die Tracking-Scripts injizieren koennen
LAYOUT_PATTERNS=(
  "src/app/layout.tsx"
  "src/app/layout.jsx"
  "app/layout.tsx"
  "pages/_app.tsx"
  "pages/_document.tsx"
  "astro.config.mjs"
  "nuxt.config.ts"
)

STAGED=$(git diff --cached --name-only --diff-filter=ACMR)
if [[ -z "$STAGED" ]]; then
  exit 0
fi

SENSITIVE_FILES=""
while IFS= read -r file; do
  [[ -z "$file" ]] && continue
  lower=$(echo "$file" | tr '[:upper:]' '[:lower:]')
  # "author(s)" is not "auth": drop it from the match text, but keep authorization/authorisation
  probe="${lower//authoriz/auth-iz}"
  probe="${probe//authoris/auth-is}"
  probe="${probe//author/}"

  for pat in "${SENSITIVE_PATTERNS[@]}"; do
    if [[ "$probe" == *"$pat"* ]]; then
      SENSITIVE_FILES+="  $file  (Pattern: $pat)"$'\n'
      break
    fi
  done

  for lay in "${LAYOUT_PATTERNS[@]}"; do
    if [[ "$lower" == "$lay" || "$lower" == *"$lay" ]]; then
      SENSITIVE_FILES+="  $file  (Layout/Root-Komponente)"$'\n'
      break
    fi
  done
done <<<"$STAGED"

if [[ -z "$SENSITIVE_FILES" ]]; then
  exit 0
fi

# YYYY-MM-DD -> epoch seconds (GNU date, then BSD date); prints nothing for an invalid date
date_to_epoch() {
  date -u -d "$1" +%s 2>/dev/null || date -u -j -f "%Y-%m-%d %H:%M:%S" "$1 00:00:00" +%s 2>/dev/null || true
}

# Audit time as epoch seconds. The file mtime is no evidence: git clone/checkout sets it to "now".
# Order: date in the file ("Auditiert am", then "Stand"), last commit of the file, mtime only if the file
# was never committed. Dates in the future are ignored.
audit_epoch() {
  local file="$1" now="$2" label day epoch
  for label in "Auditiert am" "Stand:"; do
    day=$(grep -m1 -F "$label" "$file" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}' | head -n1 || true)
    [[ -z "$day" ]] && continue
    epoch=$(date_to_epoch "$day")
    if [[ -n "$epoch" ]] && (( epoch <= now + 86400 )); then
      echo "$epoch"
      return
    fi
  done
  epoch=$(git log -1 --format=%ct -- "$file" 2>/dev/null || true)
  if [[ -z "$epoch" ]]; then
    epoch=$(stat -c %Y "$file" 2>/dev/null || stat -f %m "$file" 2>/dev/null || echo 0)
  fi
  echo "$epoch"
}

# Pruefe Audit-Alter
AUDIT_FILE="docs/legal-audit/LegalAudit.md"
AUDIT_AGE_DAYS=-1
AUDIT_STATUS="FEHLT"

if [[ -f "$AUDIT_FILE" ]]; then
  NOW=$(date +%s)
  AUDIT_AGE_DAYS=$(( (NOW - $(audit_epoch "$AUDIT_FILE" "$NOW")) / 86400 ))
  if (( AUDIT_AGE_DAYS <= MAX_AGE_DAYS )); then
    AUDIT_STATUS="AKTUELL ($AUDIT_AGE_DAYS Tage alt)"
  else
    AUDIT_STATUS="VERALTET ($AUDIT_AGE_DAYS Tage alt, max $MAX_AGE_DAYS)"
  fi
fi

# Ausgabe
echo "" >&2
echo "==== legal-audit-de Pre-Commit Legal-Check ====" >&2
echo "" >&2
echo "Rechts-relevante Dateien in diesem Commit:" >&2
echo "$SENSITIVE_FILES" >&2
echo "Letztes Legal-Audit: $AUDIT_STATUS" >&2
echo "" >&2

if [[ "$AUDIT_STATUS" == "FEHLT" ]]; then
  echo "⚠  HINWEIS: Noch kein Audit durchgefuehrt." >&2
  echo "   Empfehlung: cd <anwalt_claude> && claude → /legal-audit \"$(pwd)\"" >&2
  if [[ "$STRICT" == "1" ]]; then
    echo "STRICT-Modus aktiv — Commit blockiert. Audit durchfuehren oder STRICT=0." >&2
    exit 1
  fi
elif [[ "$AUDIT_AGE_DAYS" -gt "$MAX_AGE_DAYS" ]]; then
  echo "⚠  WARNUNG: Legal-Audit ist veraltet ($AUDIT_AGE_DAYS Tage alt)." >&2
  echo "   Empfehlung: Re-Audit durchfuehren." >&2
  echo "   → /legal-audit \"$(pwd)\" --compare" >&2
  if [[ "$STRICT" == "1" ]]; then
    echo "STRICT-Modus aktiv — Commit blockiert." >&2
    exit 1
  fi
else
  echo "✓  Audit-Status OK — aber pruefe, ob die Aenderungen neue Findings ausloesen." >&2
fi

echo "" >&2
echo "Dieser Hook ist non-blocking (ausser STRICT=1). Commit geht weiter." >&2
echo "=============================================" >&2
echo "" >&2

exit 0
