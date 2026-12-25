#!/bin/bash
# tools/check.sh 5.4          -> draws every figure of section 5.4 at four widths and lists layout faults
# tools/check.sh 5            -> the same for the figures kept in figs/ch5.js
# tools/check.sh 5.4 out.png "5.4.1,5.4.2" 5 3 1900,2600  -> contact sheet at t=5 s, 3 columns
# Only one browser runs at a time; other calls wait their turn.
D="$(cd "$(dirname "$0")" && pwd)"; K="$HOME/.cache/safe_ai_check"; mkdir -p "$K"; exec 9>"$K/lock"; flock 9
T=$(mktemp -d -p "$K"); export TMPDIR="$T"; trap 'rm -rf "$T"' EXIT
C="google-chrome --headless=new --disable-gpu --no-first-run --hide-scrollbars --allow-file-access-from-files --user-data-dir=$T"
if [ -z "$2" ]; then timeout 100 $C --window-size=1500,1000 --virtual-time-budget=40000 --dump-dom "file://$D/check.html?ch=$1" 2>/dev/null | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/.*<pre id="out">//;s/<\/pre>.*//' | sed 's/&lt;/</g;s/&gt;/>/g'
else timeout 100 $C --window-size=${6:-1900,2600} --virtual-time-budget=15000 --screenshot="$2" "file://$D/check.html?ch=$1&show=$3&t=${4:-5}&n=${5:-3}" 2>/dev/null; fi
