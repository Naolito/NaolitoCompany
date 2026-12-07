import io
fn='02-respuesta.html'; s=io.open(fn,encoding='utf-8').read()
pairs=[
 ('<h3>Para tenerlo mañana</h3>','<h3>Para llevárselo hoy de tienda</h3>'),
 ('Contar con una cámara detrás del tablero: es de 3 mm y los ganchos necesitan hueco. Fepre vende <a href="https://www.obramat.es/productos/distanciador-pared-para-panel-perforado-6uds-fepre-25024094.html" target="_blank">distanciadores de pared</a> para eso (4,16 € las 6 unidades).','Prever separación entre el tablero y la pared: Fepre vende <a href="https://www.obramat.es/productos/distanciador-pared-para-panel-perforado-6uds-fepre-25024094.html" target="_blank">distanciadores de pared</a> para su panel (4,16 € las 6 unidades) y el fabricante alemán Lochfabrik entrega el suyo con arandelas distanciadoras de 4 mm.'),
]
for a,b in pairs:
    if a not in s: print('MISSING',a[:50])
    s=s.replace(a,b)
io.open(fn,'w',encoding='utf-8',newline='\n').write(s)
