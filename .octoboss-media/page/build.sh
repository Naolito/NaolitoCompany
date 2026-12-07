#!/usr/bin/env bash
# Une las piezas en la página final.
cd "$(dirname "$0")"
cat 01-head.html 02-respuesta.html 03-tabla-a.html 03-tabla-b.html 04-planchas.html 05-ganchos.html 05-ganchos-b.html 06-lamas.html 08-fuentes.html > ../paneles-perforados-tiendas.html
wc -l ../paneles-perforados-tiendas.html
grep -o "[A-Z]\{4,\}_[A-Z_]\{2,\}" ../paneles-perforados-tiendas.html | sort -u
