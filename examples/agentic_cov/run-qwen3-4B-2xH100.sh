#!/bin/bash
set -euo pipefail
: "${CHORUS_ROOT:?Use the CHORUS CLI or set CHORUS_ROOT to its checkout}"
exec bash "${CHORUS_ROOT}/scripts/train.sh" "$@"
