#!/bin/bash -xv

# Script to distribute jobs from an ASCII file to multiple cores.

file=$1
N=$2

awk '{print $0 > "jobs"NR%'${N}'"'_$$'.sh"}' $file

for i in `seq $N`
do
  screen -S jobs$[$i-1]_$$.sh -d -m nice bash jobs$[$i-1]_$$.sh
done
