# source crawl.sh — safe helpers for studying ONE app on a connected Android phone.
# Before sourcing:  export APP=com.example.app OUT=/abs/path/screens   (ANDROID_SERIAL if 2+ phones)
# Optional: AD_Y="320-500" (y band of a banner ad, never tapped), ODD_RE='Apply|Exit full screen' (texts
# that mean the crawl left the flow it was in), PANEL_TOP=1400 (y where a scrolling sheet starts).
export PATH="$PATH:$HOME/Library/Android/sdk/platform-tools"
_CR_DIR=$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)
: ${APP:?set APP=package.name} ${OUT:?set OUT=folder}; mkdir -p "$OUT"
w(){ python3 -c "import time;time.sleep($1)"; }
focus(){ adb shell dumpsys window | grep mCurrentFocus | grep -v "=null" | tail -1 | sed 's/.* //;s/}//'; }
# g: guard before EVERY input. Our app (or its own pop-up) in front -> ok; an ad, another app, a system
# dialog -> stop. The person may be using the phone too; never fight them for it.
g(){ local f=$(focus)
  [ "$f" = Window ] && adb shell dumpsys window | grep mFocusedApp | grep -q "$APP" && f=$APP/popup
  case $f in *AdActivity*|*ads.*|*unity3d*|*applovin*|*ironsource*) echo "AD in front ($f): stop"; return 1;;
    $APP/*) return 0;; *) echo "not our app ($f): stop"; return 1;; esac; }
_dump(){ adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1; adb pull -q /sdcard/ui.xml "$OUT/.ui.xml" 2>/dev/null; }
# cap NAME: screenshot + layout xml + readable list of elements (T = tappable)
cap(){ g || return 1; adb exec-out screencap -p > "$OUT/$1.png"; _dump; cp "$OUT/.ui.xml" "$OUT/$1.xml"
  python3 "$_CR_DIR/nodes.py" "$OUT/$1.xml" > "$OUT/$1.txt"; echo "$1: $(wc -l < "$OUT/$1.txt") elements"; }
t(){ g || return 1; adb shell input tap $1 $2; w ${3:-1.2}; }
sw(){ g || return 1; adb shell input swipe $1 $2 $3 $4 ${5:-350}; w 1; }
back(){ g || return 1; adb shell input keyevent 4; w 1.2; }
# tn LABEL [nth] [wait]: tap the element whose text or content-desc is exactly LABEL (read from a fresh
# layout, so positions are never guessed). Refuses the ad band.
tn(){ g || return 1; _dump
  local xy=$(python3 - "$OUT/.ui.xml" "$1" "${2:-1}" <<'P'
import re,sys
s=open(sys.argv[1]).read(); hits=[]
for x in re.findall(r'<node [^>]*>',s):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',x))
    if sys.argv[2] in (a.get('text'),a.get('content-desc')):
        l,t,r,b=map(int,re.findall(r'\d+',a['bounds'])); hits.append(f"{(l+r)//2} {(t+b)//2}")
n=int(sys.argv[3]); print(hits[n-1] if len(hits)>=n else '')
P
); [ -n "$xy" ] || { echo "no '$1' on screen"; return 1; }
  local y=${xy#* }; if [ -n "$AD_Y" ]; then local a=${AD_Y%-*} b=${AD_Y#*-}; [ $y -ge $a -a $y -le $b ] && { echo "'$1' is in the ad band: skip"; return 1; }; fi
  adb shell input tap ${xy% *} $y; w ${3:-1.5}; }
# odd FILE.txt: true when the screen shows something that means we left the flow (set ODD_RE)
odd(){ [ -n "$ODD_RE" ] && grep -Eq "$ODD_RE" "$1" && { echo "unexpected screen in $1: stop"; return 0; }; return 1; }
# sc NAME: capture, then scroll a sheet at the far-left edge (x=12, where no slider lives) until the
# pixels below PANEL_TOP stop changing; saves NAME_s1, NAME_s2 ... then scrolls back.
sc(){ cap $1 || return 1; odd "$OUT/$1.txt" && return 1; local i=1 prev
  while [ $i -le 8 ]; do
    g || return 1; adb shell input swipe 12 2150 12 1500 600; w 1.2
    cap ${1}_s$i >/dev/null || return 1; odd "$OUT/${1}_s$i.txt" && return 1
    prev="$OUT/$1"; [ $i -gt 1 ] && prev="$OUT/${1}_s$((i-1))"
    if python3 "$_CR_DIR/same.py" "$prev.png" "$OUT/${1}_s$i.png" ${PANEL_TOP:-1400}; then rm "$OUT/${1}_s$i".*; break; fi
    i=$((i+1)); done
  echo "$1: $((i-1)) scrolls"; for k in 1 2 3 4 5; do adb shell input swipe 12 1500 12 1900 300; done; w 1; }
# hs r|l: scroll the first HorizontalScrollView (a tab row) to its start (r) or end (l)
hs(){ g || return 1; _dump
  local y=$(python3 - "$OUT/.ui.xml" <<'P'
import re,sys
for x in re.findall(r'<node [^>]*>',open(sys.argv[1]).read()):
    if 'HorizontalScrollView' in x:
        t,b=map(int,re.findall(r'\d+',re.search(r'bounds="([^"]*)"',x).group(1))[1::2]); print((t+b)//2); break
P
); [ -n "$y" ] || return 1
  if [ $1 = r ]; then adb shell input swipe 150 $y 950 $y 300; else adb shell input swipe 950 $y 150 $y 300; fi; w 1; }
# tab NAME MARK: make the panel of tab NAME show (MARK = a text only that panel has). Tapping an open tab
# usually CLOSES it, so look first and tap only when MARK is missing.
tab(){ local k; for k in 1 2 3 4; do cap _t >/dev/null || return 1
  grep -q "'$2'" "$OUT/_t.txt" && { rm -f "$OUT"/_t.*; return 0; }
  grep -q "'$1'" "$OUT/_t.txt" || { hs r; hs r; cap _t >/dev/null; grep -q "'$1'" "$OUT/_t.txt" || { hs l; hs l; }; }
  tn "$1" || { rm -f "$OUT"/_t.*; return 1; }; done; rm -f "$OUT"/_t.*; echo "panel $1 did not open"; return 1; }
# rec NAME SECONDS ACTION...: record the screen (watch-only) while ACTION runs, e.g. rec sheet_open 5 tn "Audio"
# scrcpy needs ~3 s before frames flow, so the action starts after that. Saved to $OUT/../videos/NAME.mp4.
rec(){ local n=$1 s=$2; shift 2; g || return 1; local d="$OUT/../videos"; mkdir -p "$d"
  scrcpy --no-window --no-control --no-audio --time-limit=$s --record="$d/$n.mp4" >/dev/null 2>&1 &
  local pid=$!; w 3; "$@"; wait $pid
  g >/dev/null || { rm -f "$d/$n.mp4"; echo "front app changed: recording deleted"; return 1; }
  echo "$d/$n.mp4"; }
