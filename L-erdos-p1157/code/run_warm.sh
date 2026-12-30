#!/bin/bash
# For each (n, group): anneal inside the group table, then warm-start an unconstrained anneal from that optimum.
A=/private/tmp/claude-1429503521/s/725946816289/scratchpad/anneal
job(){ n=$1; g=$2
  $A $n 30000000 1 3.0 0.05 2 out/table_$g.txt > out/warm_grp_${g}.txt
  gt=$(head -1 out/warm_grp_${g}.txt | sed 's/.*best_tri=//')
  for s in 1 2; do for T0 in 0.7 2.0; do
    $A $n 60000000 $s $T0 0.05 0 out/warm_grp_${g}.txt > out/warm_gen_${g}_T${T0}_s$s.txt
    echo "n=$n $g group=$gt warm(T0=$T0,s=$s)=$(head -1 out/warm_gen_${g}_T${T0}_s$s.txt | sed 's/.*best_tri=//')"
  done; done; }
job 16 Z2^4 & job 16 Z4xZ4 & job 20 Z2^2xZ5 & job 20 D10 & job 24 Z2^3xZ3 & job 24 D12 & job 24 Z2xZ12 &
wait
