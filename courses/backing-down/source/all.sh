exec 9>lock; flock -n 9 || exit
for c in d2b d1c d2a d2c d3a d3b d3c; do [ -f $c.ok ] || python3 mat.py $c; done
for d in d1 d2 d3; do [ -f $d.done ] && continue; python3 ren.py $d 0 2 & p=$!; python3 ren.py $d 1 2; wait $p; python3 comp.py $d; done
echo ALLDONE
