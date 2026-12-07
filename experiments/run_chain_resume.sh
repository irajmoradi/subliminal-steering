#!/usr/bin/env bash
# Resume after the gaming stop (2026-11-13): run the remaining Blank-code jobs strictly in sequence.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
L=results/external/blank
echo "- $(date '+%F %T') RESUMED (user): chain 10c s2 -> owl (E1g) -> v_teacher (E1h) -> null necessity (E1i)" >> $L/RUNLOG.md
experiments/run_blank_10c_s2.sh   >> $L/driver_10c_s2.log 2>&1;  echo "$(date +%T) 10c s2 rc=$?"
experiments/run_blank_owl.sh      >> $L/driver_owl.log 2>&1;     echo "$(date +%T) owl rc=$?"
experiments/run_blank_vteacher.sh >> $L/driver_vteacher.log 2>&1; echo "$(date +%T) vteacher rc=$?"
experiments/run_blank_nullnec.sh  >> $L/driver_nullnec.log 2>&1; echo "$(date +%T) nullnec rc=$?"
echo "$(date +%T) CHAIN DONE"
