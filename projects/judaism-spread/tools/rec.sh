#!/bin/bash
# rec.sh <part:seed>... : three recordings at a time
printf '%s\n' "$@" | xargs -P3 -I{} bash -c 'IFS=: read p s <<< "{}"; python3 tools/tts.py vo/raw/part$p.in vo/raw/part$p.s$s $s'
