#!/usr/bin/env bash
# After Exp 10c seed 2 (ours + Blank's code), run E1g (owl identity-line contrast in Blank's code).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
while pgrep -f "run_exp10c_s[2][.]sh" >/dev/null; do sleep 60; done
echo "$(date +%T) 10c s2 finished; starting E1g (owl)"
experiments/run_blank_owl.sh >> results/external/blank/driver_owl.log 2>&1
echo "$(date +%T) QUEUE3 DONE"
