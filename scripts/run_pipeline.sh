#!/usr/bin/env bash
# Env-only signing key. Never hardcode, write, or pass the key on argv.
set -euo pipefail
: "${STACK_SIGNING_KEY:?STACK_SIGNING_KEY must be set in the environment (rotate any previously committed value)}"
SCRIPT_NAME="src/cra_quantum_mesh.py"
if [ ! -f "$SCRIPT_NAME" ]; then echo "Error: $SCRIPT_NAME not found" >&2; exit 1; fi
python3 "./$SCRIPT_NAME"
