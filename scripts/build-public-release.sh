#!/bin/sh
set -eu
if [ "$#" -ne 2 ]; then
  echo 'Usage: build-public-release.sh SOURCE NEW_DESTINATION' >&2
  exit 2
fi
exec python3 -B "$(dirname "$0")/release.py" build "$1" "$2"
