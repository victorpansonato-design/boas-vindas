#!/usr/bin/env bash
# usage: oeval.sh <pageId> <jsfile> [outfile]
P="$1"; JS="$2"; OUT="$3"; D="$(dirname "$0")"
B64=$(base64 -w0 "$JS")
EXPR="(0,eval)(decodeURIComponent(escape(atob('$B64'))))"
if [ -n "$OUT" ]; then orca eval --page "$P" --expression "$EXPR" --json | python "$D/out.py" > "$OUT"; wc -c "$OUT"
else orca eval --page "$P" --expression "$EXPR" --json | python "$D/out.py"; fi
