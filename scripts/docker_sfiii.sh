#!/usr/bin/env bash
# Author SFIII via Compose profile `sfiii` — record (default) or live X11 watch.
#
# Record (Xvfb inside container → video/*.mp4; watch the file after):
#   scripts/docker_sfiii.sh record -- -n 1 --agent heuristic --seed 1000 --throttle
#
# System One on NVIDIA (opt-in; default Compose Ollama is CPU / TA-safe):
#   scripts/docker_sfiii.sh --gpu record -- -n 1 --agent system_one --model tev1:0.8b \
#     --seed 1000 --throttle
#
# Live window on host (must allow X clients; do not click/resize MAME):
#   scripts/docker_sfiii.sh live -- -n 1 --agent heuristic --seed 1000
#
# Smoke:
#   scripts/docker_sfiii.sh record-smoke
#   scripts/docker_sfiii.sh --gpu live-smoke
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

USE_GPU=0
if [[ "${SFIII_DOCKER_GPU:-}" == "1" ]]; then
  USE_GPU=1
fi

# Leading global flags before MODE.
while [[ $# -gt 0 ]]; do
  case "$1" in
    --gpu) USE_GPU=1; shift ;;
    --no-gpu) USE_GPU=0; shift ;;
    -h|--help) MODE=help; break ;;
    *) break ;;
  esac
done

MODE="${1:-}"
shift || true

usage() {
  sed -n '2,16p' "$0" | sed 's/^# \?//'
  exit 2
}

[[ -n "${MODE}" && "${MODE}" != "help" ]] || usage

compose=(docker compose -f docker-compose.yml)
if [[ "${USE_GPU}" -eq 1 ]]; then
  compose+=(-f docker-compose.gpu.yml)
  echo "Compose Ollama: GPU overlay (docker-compose.gpu.yml)"
else
  echo "Compose Ollama: CPU (pass --gpu for NVIDIA)"
fi
compose+=(--profile sfiii)

# Bring ollama up under the selected compose files so gpus: toggles apply.
ensure_ollama() {
  "${compose[@]}" up -d ollama
}

stamp="$(date -u +%Y%m%dT%H%M%SZ)"

case "${MODE}" in
  record-smoke)
    ensure_ollama
    OUT="video/smoke_${stamp}.mp4"
    echo "Docker SFIII record-smoke → ${OUT}"
    "${compose[@]}" run --rm \
      sfiii-agent \
      scripts/with_xvfb_record.sh "${OUT}" -- \
      python scripts/sfiii_smoke.py
    ;;
  record)
    if [[ "${1:-}" == "--" ]]; then shift; fi
    ensure_ollama
    OUT="${SFIII_RECORD_OUT:-video/mame_${stamp}.mp4}"
    # Default a few seconds after KO so the splash isn't cut by env.close().
    # Override with --post-hold-s N or SFIII_POST_HOLD_S=0.
    extra=()
    if [[ "$*" != *"--post-hold-s"* && -z "${SFIII_POST_HOLD_S:-}" ]]; then
      extra=(--post-hold-s "${SFIII_RECORD_POST_HOLD_S:-5}")
    fi
    echo "Docker SFIII record → ${OUT} args=$* ${extra[*]:-}"
    "${compose[@]}" run --rm \
      sfiii-agent \
      scripts/with_xvfb_record.sh "${OUT}" -- \
      python scripts/sfiii_eval_trials.py --roms /roms "$@" "${extra[@]}"
    ;;
  live-smoke)
    echo "Docker SFIII live-smoke DISPLAY=${DISPLAY:-unset}"
    if [[ -z "${DISPLAY:-}" ]]; then
      echo "error: DISPLAY unset — open a desktop session or use record-smoke" >&2
      exit 1
    fi
    ensure_ollama
    xhost +local:root >/dev/null 2>&1 || xhost + >/dev/null
    "${compose[@]}" run --rm \
      -e "DISPLAY=${DISPLAY}" \
      sfiii-agent \
      python scripts/sfiii_smoke.py
    ;;
  live)
    if [[ "${1:-}" == "--" ]]; then shift; fi
    echo "Docker SFIII live DISPLAY=${DISPLAY:-unset} args=$*"
    if [[ -z "${DISPLAY:-}" ]]; then
      echo "error: DISPLAY unset — use: $0 record -- ..." >&2
      exit 1
    fi
    ensure_ollama
    xhost +local:root >/dev/null 2>&1 || xhost + >/dev/null
    "${compose[@]}" run --rm \
      -e "DISPLAY=${DISPLAY}" \
      sfiii-agent \
      python scripts/sfiii_eval_trials.py --roms /roms --throttle "$@"
    ;;
  *)
    usage
    ;;
esac
