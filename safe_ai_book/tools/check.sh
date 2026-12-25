#!/bin/bash
# tools/check.sh 2            -> lists layout faults for chapter 2
# tools/check.sh 2 out.png "2.1.,2.2." 5 3 1900,2600  -> contact sheet at t=5 s, 3 columns
D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$HOME/.cache/safe_ai_check"; export TMPDIR="$HOME/.cache/safe_ai_check"; T=$(mktemp -d); export TMPDIR="$T"; trap 'rm -rf "$T"' EXIT
C="google-chrome --headless=new --disable-gpu --no-first-run --hide-scrollbars --allow-file-access-from-files --user-data-dir=$T"
if [ -z "$2" ]; then timeout 100 $C --window-size=1500,1000 --virtual-time-budget=40000 --dump-dom "file://$D/check.html?ch=$1" 2>/dev/null | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/.*<pre id="out">//;s/<\/pre>.*//' | sed 's/&lt;/</g;s/&gt;/>/g'
else timeout 100 $C --window-size=${6:-1900,2600} --virtual-time-budget=15000 --screenshot="$2" "file://$D/check.html?ch=$1&show=$3&t=${4:-5}&n=${5:-3}" 2>/dev/null; fi
