exec 9>lock; flock -n 9 || exit
[ -f d2c.ok ] || python3 mat.py d2c
for d in d1a d1 d2 d3; do [ -f $d.done ] && continue; python3 ren.py $d 0 2 & p=$!; python3 ren.py $d 1 2; wait $p; python3 comp.py $d; done
echo ALLDONE
