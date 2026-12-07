import io,sys
def sub(fn, pairs):
    s=io.open(fn,encoding='utf-8').read()
    for a,b in pairs:
        if a not in s: print('MISSING',fn,a[:40]); continue
        s=s.replace(a,b)
    io.open(fn,'w',encoding='utf-8',newline='\n').write(s)
P='<span class="b pub">publicado</span>'; C='<span class="b calc">calculado</span>'; N='<span class="b no">no encontrado</span>'; S='<span class="b snip">sin abrir</span>'; A='<span class="b ask">bajo presupuesto</span>'
sub('04-planchas.html',[
 ('TOSIZE_IMG','octoboss-media:7e92c364f8b3757baf824467ac34b5c6ad0e971f61dd2216e1a7e31eabccb2b0'),
 ('TOSIZE_MAX','<strong>Máximo 230 × 110 cm</strong>: no llega a 244 × 122 '+P),
 ('TOSIZE_PRICE','230 × 110 cm: <strong>78,89 €</strong><br>122 × 61 cm: 23,20 €<br>90 × 60 cm: 16,84 €<br><small>con IVA, en su configurador</small> '+P+'<br><small>78,89 ÷ 1,21 = 65,20 € sin IVA</small> '+C),
 ('Desde <strong>31,18 €/m²</strong> <span class="b pub">publicado</span>','<strong>31,18 €/m²</strong> con IVA '+P+'<br>31,18 ÷ 1,21 = 25,77 €/m² sin IVA '+C),
 ('<td>TAHU_IMG</td>','<td><img src="octoboss-media:4bbcd3d107d4c48d833ca1059b754202bb46d3c63f8b5a2b29b0e409ef767153" alt="Tablex lacado perforado de Tahubrico"></td>'),
 ('TAHU_COLOR','<strong>La ficha no dice el color</strong> y su foto genérica muestra tableros marrones: confirmar que sea blanco. '+N),
 ('TAHU_SHIP',N+'.'),
 ('MORE_PLANCHAS','''<tr>
 <td><span class="ph"></span></td>
 <td class="name"><strong>Tableros Málaga</strong> (Grupo Miña)<br><a href="https://www.tablerosmalaga.com/tableros/" target="_blank">Tableros de fibras</a><br><small>El almacén de Málaga donde preguntar.</small></td>
 <td class="w">Tiene categoría de tableros de fibras; su buscador no da nada por «perforado». '''+N+'''</td>
 <td class="n">—</td><td class="w">—</td>
 <td class="n">'''+A+'''</td><td class="n">—</td>
 <td class="w">'''+N+'''</td>
 <td class="w">Plaza San Fermín 1, 29003 Málaga. Tel. 952 34 99 47, maderas@tablerosmalaga.com '''+P+'''<br><small>Maderas Polanco tampoco lo lista y Gabarró Málaga solo vende a profesionales.</small></td>
</tr>'''),
 ('La hoja de un distribuidor (<a href="https://reyna.es/wp-content/uploads/2020/02/Ficha-Tablex-feb.2020.pdf" target="_blank">Reyna, 2020</a>) llama al blanco «Blanco – Perforado P5·25», sin explicar el código <span class="b pub">publicado</span>. Para ganchos interesa la de 5 mm cada 25–26 mm; la de 3 mm cada 15 mm no admite ganchos de varilla de 4 mm.',
  'En su web dice que el pintado se vende como «Mobelpan» y que hay «patrones de perforado con huecos de 5 o 7 mm y paso de 25,4 mm, u otros bajo petición» (<a href="https://www.betanzoshb.es/hardboard/acabados/" target="_blank">acabados</a>) '+P+'. Los distribuidores llaman al blanco «Perforado P5·25» (<a href="https://reyna.es/wp-content/uploads/2020/02/Ficha-Tablex-feb.2020.pdf" target="_blank">Reyna</a>) o «P5/25.4 blanco B021 LM 3 mm» (<a href="https://fontanasrl.odoo.com/shop/2490-mobelpan-perforado-p5-25-4-blanco-b021-lm-3mm-4x8-25769?page=9" target="_blank">Fontana</a>) '+P+'. Leído junto, el blanco de serie sería de <strong>5 mm cada 25,4 mm</strong>, la trama de los ganchos de tienda; es una deducción, ninguna página lo define letra por letra, así que hay que pedirlo así. La de 5 cada 13 y la de 3 cada 15 no sirven para ganchos dobles ni de varilla de 4 mm.'),
 ('Preguntar si es la trama de 5 mm cada 25–26 mm.','Preguntar si es la «P5·25» del fabricante (5 mm cada 25,4 mm).'),
 ('Solo vende a empresas y profesionales, no a particulares.','Solo vende a empresas y profesionales, no a particulares (Naolito lo es).'),
 ('la página de tablex de Fustes Gilabert ya no existe.','la página de tablex de Fustes Gilabert ya no existe; Mausa solo lista tablex crudo sin perforar (3 mm a 7,20 €/m²); Maderas Planes, Macusa, Fustes Closa, Garcia Faura y Boutique del Tablero no devuelven nada en su buscador. Fuera de Cataluña, Grupo Cámara (Valladolid) anuncia el tablex perforado blanco a 17,29 €, solo con recogida '+S+'.'),
])
sub('08-fuentes.html',[
 ('FUENTES_ALMACENES','También Mausa, Maderas Planes, Macusa, Fustes Closa, Garcia Faura, Boutique del Tablero, Carpintek, Tableros Málaga y Maderas Polanco (buscador de cada web), y las portadas de Tabiexpert, Tot Fusta y Brikum. En Tosize se usó el configurador con el código postal 08002, sin llegar al carrito.'),
 ('FUENTES_EUROPA','Betanzos HB (el fabricante del Tablex) y su ficha técnica; Lochfabrik, Bauhaus.de, Carl Götz y toom (Alemania); SM Bois, Wood &amp; Ply y Castorama (Francia); Opmaatzagen.nl y Brico.be.'),
 ('FESMES_NOTE','la ficha ya no existe (404) y ese precio es de una copia de archivo de 2018. FesMés es una cadena catalana con tiendas en Palafolls, Vic y Manresa; hoy solo lista tablex crudo.'),
 ('NOABIERTAS_EXTRA','''<li><strong>Almacenes</strong>: Grupo Cámara (el dominio no responde), Cadena88, BricoCentro, Maderas Marbella y las direcciones de los centros de Mausa. Fustes Borràs, Fustes Sebastià, Pujol Fustes y Maderas del Mediterráneo no se localizaron en la web.</li>
 <li><strong>Europa, sin revisar por tiempo</strong>: OBI, Hornbach, Globus, Modulor y los cortadores online alemanes; los buscadores de Leroy Merlin de Francia, Italia y Portugal, Gamma, Praxis y Hubo; y si Amazon.de envía a España los paneles de Lochfabrik. George &amp; Willy y Kreisdesign devolvieron error.</li>'''),
])
