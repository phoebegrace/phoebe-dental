#!/bin/bash
# renders every picture into ../raw, one at a time
cd "$(dirname "$0")"; O=../raw; mkdir -p $O; P=/home/user/bvenv/bin/python
run(){ n=$1; shift; [ -f $O/$n.png ] && return; $P "$@" > $O/$n.log 2>&1; echo "$n $?" >> $O/status.txt; }
run hero hero.py $O/hero.png 1100 1100 32 0
run teeth_c teeth.py $O/teeth_c.png 1280 720 32 -.5 c
run teeth_n teeth.py $O/teeth_n.png 1280 720 32 -.5 n
run teeth_w teeth.py $O/teeth_w.png 1280 720 32 -.5 w
run teeth_a teeth.py $O/teeth_a.png 1280 720 32 -.5 a
run teeth_aw teeth.py $O/teeth_aw.png 1280 720 32 -.5 aw
run hero2 hero.py $O/hero2.png 720 720 28 0 0.9
run clinic clinic.py $O/clinic.png 1280 720 32 -1.05
echo QUEUE1 >> $O/status.txt
