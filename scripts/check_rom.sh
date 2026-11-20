#!/usr/bin/env bash
# Validate local Capcom ROM for the sfiii Compose profile. Never bake into images.
set -euo pipefail

ROM_DIR="${SFIII_ROMS:-/roms}"
ROM_FILE="${ROM_DIR}/sfiii3n.zip"
EXPECTED_SHA256="7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416"

if [[ ! -f "$ROM_FILE" ]]; then
  echo "error: ROM missing at ${ROM_FILE}" >&2
  echo "Copy a legal sfiii3n.zip into ./roms/ (gitignored) and remount." >&2
  echo "Expected SHA256: ${EXPECTED_SHA256}" >&2
  exit 1
fi

actual="$(sha256sum "$ROM_FILE" | awk '{print $1}')"
if [[ "$actual" != "$EXPECTED_SHA256" ]]; then
  echo "error: ROM checksum mismatch for ${ROM_FILE}" >&2
  echo "  expected: ${EXPECTED_SHA256}" >&2
  echo "  actual:   ${actual}" >&2
  exit 1
fi

echo "ROM OK: ${ROM_FILE} (sha256 match)"
exec "$@"
