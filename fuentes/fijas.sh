#!/bin/bash
# Renderiza las imagenes fijas y las maquetas del modulo interactivo.
OUT=${1:-./render/fijas}; cd "$(dirname "$0")"; mkdir -p $OUT
for k in bosques pasaje rio pileta terraza lobby detalle; do [ -f $OUT/$k.png ] || python3 ambientes.py $k $OUT/$k.png 100 40; done
for n in 2 3 4; do for f in travertino roble basalto; do [ -f $OUT/d$n-$f.png ] || python3 depto.py $n $f $OUT/d$n-$f.png 85 28; done; done
echo FIN
