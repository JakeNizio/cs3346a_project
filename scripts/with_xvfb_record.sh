#!/usr/bin/env bash
# Inside the sfiii container: virtual display + ffmpeg capture around a command.
# Usage:
#   scripts/with_xvfb_record.sh video/clip.mp4 -- python scripts/sfiii_eval_trials.py ...
set -euo pipefail

if [[ $# -lt 3 || "$2" != "--" ]]; then
  echo "usage: $0 <out.mp4> -- <command...>" >&2
  exit 2
fi

OUT="$1"
shift 2

mkdir -p "$(dirname "$OUT")"

DISPLAY_NUM="${SFIII_XVFB_DISPLAY:-99}"
export DISPLAY=":${DISPLAY_NUM}"
GEO="${SFIII_RECORD_GEO:-1280x720x24}"
SIZE="${GEO%x*}"   # 1280x720
FPS="${SFIII_RECORD_FPS:-30}"

echo "xvfb DISPLAY=${DISPLAY} geo=${GEO} → ${OUT}"

# -nocursor: hide the classic X root cursor that otherwise sits in the
# middle of every recorded frame on top of the MAME window.
Xvfb "${DISPLAY}" -screen 0 "${GEO}" -ac +extension GLX +render -noreset \
  -nocursor >/tmp/xvfb.log 2>&1 &
XVFB_PID=$!
cleanup() {
  if [[ -n "${FFMPEG_PID:-}" ]] && kill -0 "${FFMPEG_PID}" 2>/dev/null; then
    kill -INT "${FFMPEG_PID}" 2>/dev/null || true
    wait "${FFMPEG_PID}" 2>/dev/null || true
  fi
  if kill -0 "${XVFB_PID}" 2>/dev/null; then
    kill "${XVFB_PID}" 2>/dev/null || true
    wait "${XVFB_PID}" 2>/dev/null || true
  fi
}
trap cleanup EXIT

# Wait for Xvfb
for _ in $(seq 1 50); do
  if [[ -S "/tmp/.X11-unix/X${DISPLAY_NUM}" ]]; then
    break
  fi
  sleep 0.1
done

# Solid black desk so letterbox around the 4:3 MAME window isn't grey noise.
if command -v xsetroot >/dev/null 2>&1; then
  xsetroot -solid black || true
fi

# draw_mouse 0: without this, ffmpeg paints the classic X cursor onto every frame.
ffmpeg -y -loglevel error \
  -f x11grab -draw_mouse 0 -video_size "${SIZE}" -framerate "${FPS}" \
  -i "${DISPLAY}.0" \
  -c:v libx264 -pix_fmt yuv420p -preset veryfast \
  "${OUT}" >/tmp/ffmpeg_record.log 2>&1 &
FFMPEG_PID=$!
sleep 0.5

echo "recording pid=${FFMPEG_PID}; running: $*"
set +e
"$@"
RC=$?
set -e

# Stop ffmpeg cleanly so the mp4 finalizes
kill -INT "${FFMPEG_PID}" 2>/dev/null || true
wait "${FFMPEG_PID}" 2>/dev/null || true
FFMPEG_PID=""

if [[ -f "${OUT}" ]]; then
  echo "wrote ${OUT} ($(du -h "${OUT}" | awk '{print $1}')) exit=${RC}"
else
  echo "error: no recording at ${OUT} (see /tmp/ffmpeg_record.log)" >&2
  tail -n 40 /tmp/ffmpeg_record.log >&2 || true
fi
exit "${RC}"
