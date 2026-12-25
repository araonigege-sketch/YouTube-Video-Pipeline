#!/bin/bash
# cut-outs one at a time once the depth jobs are done
cd "$(dirname "$0")/.."; while pgrep -f 'tools/art.py art' >/dev/null; do sleep 2; done
"$1" tools/art.py cut 0 1
