#!/bin/sh
# Terminology & firewall lint for the public corpus.
# Fails (exit 1) on any banned pattern. Run: sh scripts/check-terminology.sh
set -eu
cd "$(dirname "$0")/.."

fail=0
report() { echo "FAIL: $1"; fail=1; }

# Tracked files, excluding this script (it contains the patterns as literals)
# and deposits/ (byte-exact mirrors of Zenodo records, pinned by SHA256SUMS;
# house style does not apply to frozen deposit artifacts)
files=$(git ls-files | grep -v '^scripts/check-terminology.sh$' | grep -v '^deposits/')

# Patterns that must never appear in the public corpus.
# em-dash (house rule: commas, never em-dash)
if echo "$files" | tr '\n' '\0' | xargs -r -0 grep -l '—' 2>/dev/null | grep .; then
  report "em-dash character found"
fi

# Firewall: esoteric/numerology associations
if echo "$files" | tr '\n' '\0' | xargs -r -0 grep -ilE 'ATTI|tarocch|numerolog|esoter|oracle|divinaz|occult' 2>/dev/null | grep .; then
  report "firewall term found (ATTI/tarocchi/numerologia/esoter/oracle/divination/occult)"
fi

# Internal paths / session markers
if echo "$files" | tr '\n' '\0' | xargs -r -0 grep -lE 'Storage0[0-9]|/root/|Testing_ACE|work86|post_v8|sessione CANON' 2>/dev/null | grep .; then
  report "internal path or session marker found"
fi

# Deprecated terminology (superseded by 'superior mapping layer'/'NLS endpoint')
if echo "$files" | tr '\n' '\0' | xargs -r -0 grep -lE 'interpretive layer|LLM interpretive' 2>/dev/null | grep .; then
  report "deprecated term 'interpretive layer' found"
fi

# Placeholders
if echo "$files" | tr '\n' '\0' | xargs -r -0 grep -lE 'TODO|FIXME|XXX' 2>/dev/null | grep .; then
  report "TODO/FIXME placeholder found"
fi

if [ "$fail" -eq 0 ]; then
  echo "terminology check: OK"
fi
exit "$fail"
