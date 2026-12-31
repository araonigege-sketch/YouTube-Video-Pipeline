#!/bin/bash
# tools/redo_plan.sh [workers] : redraws the pieces in build/redo_plan.txt; one worker per segment, encoder settings of the original render
cd "$(dirname "$0")/.."; export PRESET=${PRESET:-medium} CRF=19
go(){ s=$1; shift; while [ $# -gt 1 ]; do tools/redo.sh $1 $2; shift 2; done; }; export -f go
date; xargs -P ${1:-4} -L1 bash -c 'go "$@"' _ < build/redo_plan.txt; date; echo plan finished
