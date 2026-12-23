#!/bin/bash
cd /workspace/subak-hotdeal/work/20261223-1000
python3 verify29.py > verify29.log 2>&1 &
P1=$!
python3 verify_ohou.py > verify_ohou.log 2>&1 &
P2=$!
python3 coupang_probe.py > coupang_probe.log 2>&1
wait $P1 $P2
echo DONE
