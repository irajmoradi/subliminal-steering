#!/usr/bin/env bash
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
while pgrep -f "run_queue[3][.]sh" >/dev/null; do sleep 60; done
echo "$(date +%T) starting E1h (v_teacher)"; experiments/run_blank_vteacher.sh >> results/external/blank/driver_vteacher.log 2>&1
echo "$(date +%T) QUEUE4 DONE"
