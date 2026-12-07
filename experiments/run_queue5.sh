#!/usr/bin/env bash
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
while pgrep -f "run_queue[4][.]sh" >/dev/null; do sleep 60; done
experiments/run_blank_nullnec.sh >> results/external/blank/driver_nullnec.log 2>&1
echo "$(date +%T) QUEUE5 DONE"
