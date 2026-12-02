#!/bin/bash
# usage: ./record_all.sh <outRoot>   (3 recordings in parallel)
OUT=$1; cd "$(dirname "$0")"
while read name url; do for mode in desktop mobile; do echo "$name $url $mode"; done; done < sites.txt |
  xargs -P3 -L1 bash -c 'node record.js "$1" "'$OUT'/$0-$2" "$2" 4.4 4.5' 
