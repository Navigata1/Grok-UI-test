#!/bin/bash
# Runs the Booster gates at HEAD and writes ops/mission/evidence/G<n>-<label>-<date>.txt in the round-3 format.
set -u
R=/home/user/channel-booster; LABEL=$1; shift; DATE=$(date -u +%F); SHA=$(git -C $R rev-parse HEAD)
declare -A CMD DIR
CMD[1]='npm run verify'; DIR[1]=$R/channel-booster
CMD[2]='npm run test:package'; DIR[2]=$R/channel-booster
CMD[3]='node channel-booster/scripts/mcp-smoke.mjs'; DIR[3]=$R
CMD[4]='node channel-booster/scripts/connect-smoke.mjs'; DIR[4]=$R
CMD[5]='node channel-booster/scripts/timeline-smoke.mjs'; DIR[5]=$R
CMD[6]='node channel-booster/scripts/timeline-lua-check.mjs'; DIR[6]=$R
CMD[7]='node channel-booster/scripts/analytics-smoke.mjs'; DIR[7]=$R
CMD[8]='node channel-booster/scripts/desk-runtime.mjs'; DIR[8]=$R
CMD[9]='node channel-booster/scripts/desk-server-smoke.mjs'; DIR[9]=$R
CMD[10]='node channel-booster/scripts/standalone-check.mjs'; DIR[10]=$R
GATES=${*:-1 2 3 4 5 6 7 8 9 10}
for n in $GATES; do
  out=$R/ops/mission/evidence/G$n-$LABEL-$DATE.txt; tmp=$(mktemp)
  { echo "\$ ${CMD[$n]}"; echo "# at $SHA, $(date -u +%FT%TZ)"; } > "$tmp"
  if [ "$n" = 9 ]; then (cd ${DIR[$n]} && script -qec "${CMD[$n]}" /dev/null) >> "$tmp" 2>&1; rc=$?; else (cd ${DIR[$n]} && eval "${CMD[$n]}") >> "$tmp" 2>&1; rc=$?; fi
  echo "# exit $rc" >> "$tmp"
  sed -E 's/([?&]k=)[A-Za-z0-9_-]+/\1<launch key, redacted>/g; s/\r$//' "$tmp" > "$out"; rm -f "$tmp"
  echo "G$n exit $rc -> $out"
done
