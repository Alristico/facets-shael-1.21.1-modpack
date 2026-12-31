#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

usage() {
    cat <<'EOF'
Usage: bash release.sh [--refresh | --from-manifest]
  No option        Validate the installed profile and build the ZIP.
  --refresh        Update manifest mod pins from the profile and build.
  --from-manifest  Build from Git without local mod or ore checks.

Set the top-level version in manifest.json first.
Building replaces the ZIP for that version in releases/.
EOF
}

if (( $# > 1 )); then
    usage >&2
    exit 2
fi
case "${1-}" in
    -h|--help) usage; exit 0 ;;
    ''|--refresh|--from-manifest) ;;
    *) usage >&2; exit 2 ;;
esac

for python_cmd in python python3 py; do
    if command -v "$python_cmd" >/dev/null &&
        "$python_cmd" -B -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null; then
        exec "$python_cmd" -B tools/build.py "$@"
    fi
done
echo 'Python 3.11 or later is required. Check your Git Bash PATH.' >&2
exit 1
