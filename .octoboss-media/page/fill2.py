import io
fn='02-respuesta.html'; s=io.open(fn,encoding='utf-8').read()
pairs=[
 ('después de confirmar por teléfono que su trama de agujeros es la de ganchos.','después de confirmar por teléfono que su trama es la de ganchos (5 mm cada 25,4 mm).'),
 ('Falta un dato que nadie publica: diámetro y separación de los agujeros.','Lo fabrica Betanzos HB (A Coruña), que da para el perforado agujeros de 5 mm cada 25,4 mm; el almacén no lo publica y hay que confirmarlo.'),
 ('<div class="big">desde 31,18 €/m²</div><p><a href="#planchas">Tosize</a> lo corta a medida y publica la trama: agujeros de 4,5 mm cada 25,4 mm. Más caro, pero llega con las medidas de cada pared.</p>','<div class="big">31,18 €/m²</div><p><a href="#planchas">Tosize</a> lo corta a medida (hasta 230 × 110 cm) y publica la trama: agujeros de 4,5 mm cada 25,4 mm. Tres veces más caro, y las piezas de más de 130 × 50 cm viajan en palé, con portes desde 100 €.</p>'),
 ('Sirve la de 5 mm cada 25–26 mm; la de 3 mm cada 15 mm, no.','Sirve la de 5 mm cada 25,4 mm (la «P5·25»); las de 5 cada 13 y 3 cada 15, no. Preguntar también si lo cortan a medida y cuánto cuesta llevarlo al Gòtic.'),
 ('ninguna ficha de ganchos dice que su varilla entre en un agujero de 4,5 a 5 mm de un tablero de 3 mm.','los ganchos de tienda declaran agujero de 5 mm y separación de 25 mm, pero ninguna ficha española habla de un tablero de 3 mm.'),
]
for a,b in pairs:
    if a not in s: print('MISSING',a[:50])
    s=s.replace(a,b)
io.open(fn,'w',encoding='utf-8',newline='\n').write(s)
