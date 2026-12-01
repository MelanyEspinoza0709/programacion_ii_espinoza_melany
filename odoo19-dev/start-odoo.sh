#!/bin/bash

set -e

cd "$(dirname "$0")"
export PYTHONPATH="$PWD/venv/lib/python3.12/site-packages${PYTHONPATH:+:$PYTHONPATH}"

if [[ "${1:-}" == "scaffold" ]]; then
    shift
    exec venv/bin/python odoo/odoo-bin scaffold "$@"
fi

exec venv/bin/python odoo/odoo-bin --config odoo-dev.conf "$@"
