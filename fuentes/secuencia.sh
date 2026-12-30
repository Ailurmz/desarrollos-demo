#!/bin/bash
# Renderiza la secuencia completa. Retoma donde quedo (saltea cuadros existentes).
OUT=${1:-./render}; cd "$(dirname "$0")"; rm -f $OUT/d/*.png
python3 torre.py d $OUT/d 96 0 5 20 84
python3 torre.py m $OUT/m 54 0 3 20 88
python3 torre.py d $OUT/d 96 95 1 20 84
python3 torre.py d $OUT/d 96 0 1 20 84
python3 torre.py m $OUT/m 54 0 1 20 88
echo FIN
