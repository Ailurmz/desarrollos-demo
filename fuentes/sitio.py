"""Genera las paginas HTML de la demo. uso: python sitio.py"""
import os,html
from urllib.parse import quote
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs'); WA=''   # numero con codigo de pais, solo digitos. Vacio: WhatsApp pide elegir contacto
wa=lambda t:f'https://wa.me/{WA}?text={quote(t)}'
P=lambda t:f'<span class="ct-pend">[{t}]</span>'
LOGO='<svg viewBox="0 0 32 28" aria-hidden="true" fill="currentColor"><rect x="5" y="0" width="22" height="5"/><rect x="2" y="7.6" width="22" height="5"/><rect x="8" y="15.2" width="22" height="5"/><rect x="0" y="23" width="32" height="5"/></svg>'
# Logotipo: mayusculas geometricas extra gruesas, trazadas a partir de Jost (OFL). aire = separacion entre letras
LETRAS={
    'C':('M30.4 52Q30.4 43.5 34.2 37.6Q38 31.7 44.3 28.7Q50.6 25.6 58.2 25.6Q65.3 25.6 70.6 27.4Q75.9 29.2 80 32.2Q84.1 35.1 87.3 38.4V9.3Q81.4 4.8 74.4 2.1Q67.3 -0.6 56.3 -0.6Q43.8 -0.6 33.4 3.1Q23 6.9 15.6 13.9Q8.2 20.8 4.1 30.5Q0 40.2 0 52Q0 63.8 4.1 73.5Q8.2 83.2 15.6 90.1Q23 97.1 33.4 100.9Q43.8 104.6 56.3 104.6Q67.3 104.6 74.4 101.8Q81.4 99 87.3 94.7V65.6Q84.1 68.9 80 71.8Q75.9 74.7 70.6 76.5Q65.3 78.4 58.2 78.4Q50.6 78.4 44.3 75.3Q38 72.3 34.2 66.4Q30.4 60.5 30.4 52Z',87.3),
    'A':('M28.4 85.8H81.2L80.4 65.4H29.2ZM54.5 43 67.7 73 66.2 80.2 77.6 102H109L54.5 -4.7L0 102H31.4L43.1 79.2L41.3 72.9Z',109.0),
    'N':('M67.1 2V52.9L0 -3V102H26.6V51.1L93.6 107V2Z',93.6),
    'T':('M0 26.7H28V102H55.7V26.7H83.7V2H0Z',83.7),
    'E':('M18.8 102H69.2V79.6H18.8ZM18.8 24.4H69.2V2H18.8ZM18.8 60.9H66.4V39.1H18.8ZM0 2V102H26.6V2Z',69.2),
    'R':('M27.1 57.9 53.3 102H85.6L55.6 57.9ZM0 2V102H27.7V2ZM17.7 25.4H36.9Q41.4 25.4 44.4 26.7Q47.5 28 49.1 30.5Q50.7 33 50.7 36.6Q50.7 40.1 49.1 42.7Q47.5 45.2 44.4 46.5Q41.4 47.8 36.9 47.8H17.7V68.9H39.2Q53 68.9 61.9 64.6Q70.8 60.4 75.2 52.8Q79.6 45.2 79.6 35.5Q79.6 25.6 75.2 18.1Q70.8 10.6 61.9 6.3Q53 2 39.2 2H17.7Z',85.6),
}
def palabra(aire):
    x,o=0,''
    for c,k in zip('CANTERA',(.62,.7,.95,.95,1,.62,0)):
        d,a=LETRAS[c]; o+=f'<path transform="translate({x:.1f})" d="{d}"/>'; x+=a+aire*k
    return f'<svg class="ct-palabra" viewBox="0 -5 {x:.0f} 112" aria-hidden="true" fill="currentColor">{o}</svg>'
MARCA=palabra(52)+'<span class="ct-oculto">Cantera</span>'
FL='<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 10h15M11 4l6 6-6 6"/></svg>'
FI='<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M18 10H3M9 4l-6 6 6 6"/></svg>'
WI='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M3.5 20.5l1.3-4.3A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 8.3c-.6 2.8 3.3 6.9 6.3 6.4l.7-1.7-2-1-1 .9c-1-.4-1.900-1.300-2.300-2.300l.9-1-1-2z" stroke-width="1.300"/></svg>'
NAV=[('index.html#proyectos','Proyectos'),('index.html#arma','Armá tu casa'),('index.html#espacios','Espacios'),('notas.html','Notas'),('index.html#contacto','Contacto')]
DIM={'bosques':(1400,1050),'pasaje':(1400,1050),'detalle':(1400,1050),'rio':(1000,1300),'lobby':(1000,1250),'pileta':(1600,900),'terraza':(1600,900)}
def img(k,alt,sizes='100vw',lazy=True,extra=''):
    w,h=DIM[k]; return f'<img src="assets/img/{k}.webp" srcset="assets/img/{k}-800.webp 800w, assets/img/{k}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else " fetchpriority=high"} decoding="async"{extra}>'
def pagina(fn,titulo,desc,cuerpo,tema='claro',scripts=(),cab='',og='bosques',actual=''):
    en_inicio=fn=='index.html'; h=lambda u:u.replace('index.html#','#') if en_inicio else u
    nav=''.join(f'<li><a href="{h(u)}"{" aria-current=page" if u==actual else ""}>{t}</a></li>' for u,t in NAV); navm=''.join(f'<li style="--i:{i}"><a href="{h(u)}">{t}</a></li>' for i,(u,t) in enumerate(NAV))
    hola=wa('Hola Cantera, quiero conocer los proyectos.')
    doc=f'''<!DOCTYPE html>
<html lang="es-AR" data-wa="{WA}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="claude:search" content="Demo web de Cantera, una desarrolladora inmobiliaria ficticia de Buenos Aires. {desc} En el inicio, un bloque de travertino se transforma en edificio al bajar.">
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{'#EBE6DC' if tema=='claro' else '#14100D'}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_AR"><meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/img/og.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<script>document.documentElement.classList.add('js');matchMedia('(prefers-reduced-motion: reduce)').matches||document.documentElement.classList.add('viva')</script>
{cab}<link rel="stylesheet" href="assets/css/tokens.css"><link rel="stylesheet" href="assets/css/base.css"><link rel="stylesheet" href="assets/css/components.css"><link rel="stylesheet" href="assets/css/sections.css">
</head>
<body>
<a class="ct-saltar" href="#contenido">Ir al contenido</a>
<!-- PARTE: cabecera -->
<header class="ct-cab" data-tema="{tema}"><div class="ct-cab__fila">
<a class="ct-logo" href="index.html">{LOGO}{MARCA}</a>
<nav aria-label="Principal"><ul class="ct-nav">{nav}</ul></nav>
<a class="ct-boton" href="{hola}" target="_blank" rel="noopener">{WI}<span>WhatsApp</span></a>
<button class="ct-menu-btn" type="button" aria-haspopup="dialog"><span class="ct-oculto">Abrir menú</span><i></i><i></i><i></i></button>
</div></header>
<dialog class="ct-menu" aria-label="Menú"><div class="ct-menu__top"><a class="ct-logo" href="index.html">{LOGO}{MARCA}</a><button class="ct-cerrar" type="button"><span class="ct-oculto">Cerrar menú</span><svg viewBox="0 0 20 20" aria-hidden="true" stroke="currentColor" stroke-width="2"><path d="M2 2l16 16M18 2L2 18"/></svg></button></div>
<ul>{navm}</ul><a class="ct-boton ct-boton--luz" href="{hola}" target="_blank" rel="noopener">{WI}<span>Escribinos por WhatsApp</span></a></dialog>
<main id="contenido">
{cuerpo}
</main>
<!-- PARTE: pie -->
<footer class="ct-pie" data-tema="oscuro"><div class="ct-pie__grilla">
<div><a class="ct-logo" href="index.html">{LOGO}{MARCA}</a><p>Desarrollos residenciales en Buenos Aires. Piedra, agua, sombra y luz.</p></div>
<div><h2>Sitio</h2><ul>{''.join(f'<li><a href="{h(u)}">{t}</a></li>' for u,t in NAV)}</ul></div>
<div><h2>Proyectos</h2><ul>{''.join(f'<li><a href="proyecto-{k}.html">{v["n"]}</a></li>' for k,v in OBRAS.items())}</ul></div>
<div><h2>Contacto</h2><ul><li><a href="{hola}" target="_blank" rel="noopener">WhatsApp</a></li><li>{P('Mail a confirmar')}</li><li>{P('Dirección a confirmar')}</li><li>{P('Instagram a confirmar')}</li></ul></div>
</div><p class="ct-pie__legal" style="max-width:none">Sitio de demostración. La marca, los proyectos y las imágenes son ilustrativos y no constituyen una oferta.</p></footer>
{''.join(f'<script src="assets/js/{s}.js" defer></script>' for s in (*scripts,'main'))}
</body>
</html>
'''
    open(os.path.join(OUT,fn),'w').write(doc)

OBRAS={
 'bosques':dict(n='Bosques',z='Bajo Belgrano',alt='Edificio de siete losas de travertino al anochecer, con los departamentos encendidos y jacarandás al frente',
  c='Siete losas que se corren para que cada balcón tenga su propio pedazo de cielo.',
  d=['Cada piso se desplaza unos centímetros respecto del anterior. El movimiento parece un gesto, pero resuelve cosas concretas: da sombra al living de abajo, separa los balcones entre vecinos y deja crecer el verde en los bordes.','La planta baja se abre a la pileta y al jardín, con jacarandás que en noviembre tiñen toda la vereda interior.'],g=['detalle','pileta'],t=[(2,'travertino'),(3,'travertino')]),
 'rio':dict(n='Río',z='Vicente López',alt='Torre esbelta de doce losas al atardecer, rodeada de árboles',
  c='Una torre angosta, para que ningún ambiente quede lejos de una ventana.',
  d=['Doce losas apiladas en una planta chica. Al ser angosta, la torre mira hacia más de un lado y el aire cruza la casa de punta a punta.','Arriba, la terraza se reserva para todos: pérgola, sombra y el horizonte del río.'],g=['terraza','lobby'],t=[(3,'roble'),(4,'roble')]),
 'pasaje':dict(n='Pasaje',z='Colegiales',alt='Edificio bajo de travertino y madera a la mañana, con pileta y jacarandás en flor',
  c='Pocas unidades, escala de barrio y un jardín que se cruza todos los días.',
  d=['Un edificio bajo, que respeta la altura de la cuadra. Los parasoles de madera filtran el sol de la tarde y dan intimidad sin cortinas.','Al jardín se llega a pie, no en ascensor: es el camino natural entre la vereda y la puerta de casa.'],g=['lobby','detalle'],t=[(2,'basalto'),(4,'basalto')])}
NOTAS={
 'plano':dict(t='Cómo leer un plano antes de enamorarte del render',i='d3-travertino',b='El render muestra la mejor tarde del año. El plano te cuenta cómo vas a vivir los otros días.',c='''<p>Un buen render emociona, y está bien que lo haga. Pero la casa se vive en planta. Estas son las cosas que miramos primero, con el plano sobre la mesa.</p><h2>Seguí el recorrido de todos los días</h2><p>Entrá con las bolsas del supermercado. ¿Cuántas puertas hay hasta la cocina? ¿Dónde queda el abrigo? ¿Se ve el baño desde la mesa? Si el recorrido se siente cómodo en el papel, suele serlo en la casa.</p><h2>Medí con tus muebles</h2><p>Los muebles dibujados a veces son más chicos que los reales. Anotá el largo de tu sillón y el ancho de tu cama, y marcalos en escala. Dejá lugar para pasar alrededor.</p><h2>Buscá el norte</h2><p>En Buenos Aires, un ambiente que mira al norte recibe sol buena parte del año. Al oeste, la tarde de verano se siente: ahí importan el alero, el balcón y los parasoles.</p><h2>Contá los lugares de guardado</h2><p>Placares, lavadero, baulera. Es lo que menos se mira en la visita y lo que más se extraña después de la mudanza.</p>'''),
 'pisos':dict(t='Travertino, roble o basalto: qué piso va con tu forma de vivir',i='d2-roble',b='No hay un material mejor. Hay uno que envejece como a vos te gusta.',c='''<p>El piso es lo que más superficie ocupa y lo único de la casa que tocás todo el día. Conviene elegirlo con el pie, no solo con la vista.</p><h2>Travertino</h2><p>Es una piedra porosa y cálida a la vista, con vetas horizontales. Fresca en verano y muy agradable con losa radiante. Al ser calcárea, le molestan los ácidos: el limón, el vino y el vinagre se secan en el momento. Con un sellado periódico, envejece muy bien.</p><h2>Roble</h2><p>Es el más cálido al tacto y el que mejor absorbe el ruido de los pasos. Se raya, sí, pero también se puede pulir y volver a empezar. En cocinas pide un poco más de cuidado con el agua.</p><h2>Basalto</h2><p>Oscuro, denso y muy resistente. Funciona en casas con mucha luz y mucho movimiento. En tonos tan profundos el polvo se nota más, algo para saber antes de elegirlo.</p><h2>Un consejo</h2><p>Pedí una muestra grande y dejala una semana en el piso de tu casa actual. Mirala de mañana, de noche y con la lámpara prendida.</p>'''),
 'pozo':dict(t='Comprar en pozo: diez preguntas para hacer antes de firmar',i='bosques',b='Llevalas impresas. Un desarrollador serio las contesta todas sin apuro.',c='''<p>Comprar en pozo es comprar algo que todavía no existe. Por eso la información vale tanto como la ubicación.</p><h2>Las diez preguntas</h2><ol><li>¿Quién es el titular del terreno y bajo qué figura legal se hace la obra?</li><li>¿El proyecto tiene los permisos aprobados? ¿Puedo verlos?</li><li>¿Cómo se actualizan las cuotas y con qué índice?</li><li>¿Qué pasa si la obra se atrasa?</li><li>¿Qué está incluido en la entrega y qué no? Pedí la memoria descriptiva.</li><li>¿Se puede cambiar un material o mover una pared? ¿Hasta cuándo?</li><li>¿Qué gastos se suman a la posesión y a la escritura?</li><li>¿Puedo ceder el boleto antes de la entrega?</li><li>¿Qué otras obras terminaron? ¿Puedo visitar una?</li><li>¿Quién responde después de la entrega si aparece un problema?</li></ol><h2>Antes de firmar</h2><p>Pedile a tu escribano o abogado que lea el contrato. Esta nota es una guía general y no reemplaza ese consejo.</p>''')}
def nota_img(i,cl=''):
    return f'<img src="assets/img/{i}{"-800" if i in DIM else ""}.webp" width="{800 if i in DIM else 1088}" height="{round(800*DIM[i][1]/DIM[i][0]) if i in DIM else 816}" alt="" loading="lazy" decoding="async">'
def lista_notas(tag): return ''.join(f'<a class="ct-nota" href="nota-{k}.html">{nota_img(n["i"])}<div><{tag}>{n["t"]}</{tag}><p>{n["b"]}</p></div>{FL}</a>' for k,n in NOTAS.items())

ETAPAS=[('Piedra','--fondo:#14100D;--texto:#F5F2ED','h1','Todo empieza en una piedra.','Desarrollos residenciales en Buenos Aires, pensados desde el material.',0,'Bloque de travertino en bruto'),
 ('Corte','--fondo:#211A15;--texto:#F5F2ED','h2','La cortamos donde entra la luz.','Cada losa se corre unos centímetros. Así aparecen la sombra, el balcón y la vista.',1,'El bloque cortado en siete losas separadas'),
 ('Casa','--fondo:#3E3026;--texto:#F5F2ED','h2','Le damos aire, agua y verde.','Frentes de vidrio, pileta y jardín. Lo común, tan cuidado como lo privado.',2,'Las losas convertidas en un edificio con frentes de vidrio, pileta y jacarandás'),
 ('Luz','--fondo:#14100D;--texto:#F5F2ED','h2','Y una tarde, alguien prende la luz de su casa.','Puede ser la tuya.',3,'El edificio al anochecer con todos los pisos encendidos')]
def etapa(i,e):
    ex=f'<span class="ct-corte__pista"><i></i>Bajá para abrirla</span>' if i==0 else (f'<a class="ct-boton ct-boton--luz" href="{wa("Hola Cantera, quiero conocer los proyectos disponibles.")}" target="_blank" rel="noopener">{WI}<span>Quiero conocer los proyectos</span></a>' if i==3 else '')
    return f'<div class="ct-etapa" style="{e[1]}"><div><{e[2]}>{e[3]}</{e[2]}><p>{e[4]}</p>{ex}</div><img class="ct-etapa__fija" src="assets/img/etapa-{e[5]}.webp" width="974" height="873" alt="{e[6]}" loading="lazy" decoding="async"></div>'
CORTE=f'''<!-- SECCION: corte -->
<section class="ct-corte" data-tema="oscuro" data-ruta="assets/secuencia/" data-d-cuadros="96" data-m-cuadros="54" aria-label="De la piedra al edificio">
<div class="ct-corte__fijo" data-tema="oscuro">
<div class="ct-corte__marca" aria-hidden="true">{palabra(30).replace('<svg','<svg preserveAspectRatio="xMidYMax meet"')}</div>
<picture><source media="(max-width: 599px)" srcset="assets/secuencia/m/000.webp" width="634" height="950"><img class="ct-corte__poster" src="assets/secuencia/d/000.webp" width="974" height="873" alt="" fetchpriority="high"></picture>
<canvas class="ct-corte__lienzo" role="img" aria-label="Un bloque de travertino se corta en losas y se transforma en un edificio que se ilumina al anochecer"></canvas>
{''.join(etapa(i,e) for i,e in enumerate(ETAPAS))}
<div class="ct-corte__indice" role="group" aria-label="Etapas">{''.join(f'<button type="button"><span>{e[0]}</span><i></i></button>' for e in ETAPAS)}</div>
</div></section>
<!-- /SECCION: corte -->'''
def obra(k,v,i):
    s='(max-width: 767px) 100vw, 66vw'
    return f'''<article class="ct-obra"><a class="ct-obra__foto" href="proyecto-{k}.html" tabindex="-1" aria-hidden="true"><div class="ct-losas">{img(k,'',s)}</div></a>
<div class="ct-obra__txt ct-corre" style="--d:{'-' if i%2 else ''}2.5rem"><p class="ct-obra__zona">{v['z']}</p><h3><a href="proyecto-{k}.html">{v['n']}</a></h3><p>{v['c']}</p>
<dl><div><dt>Estado</dt><dd>{P('A confirmar')}</dd></div><div><dt>Unidades</dt><dd>{P('A confirmar')}</dd></div><div><dt>Entrega</dt><dd>{P('A confirmar')}</dd></div></dl>
<a class="ct-enlace" href="proyecto-{k}.html" aria-label="Ver el proyecto {v['n']}">Ver el proyecto {FL}</a></div></article>'''
CINTA_T=['Piedra','Agua','Sombra','Madera','Luz','Jacarandá']
tira='<ul{}>'+''.join(f'<li>{t}{LOGO}</li>' for t in CINTA_T*2)+'</ul>'
ZONAS=[('Vicente López',24,13),('Núñez',36,27),('Bajo Belgrano',42,41),('Colegiales',22,54),('Palermo',46,62),('Puerto Madero',56,82)]
MAPA='''<svg viewBox="0 0 100 94" preserveAspectRatio="none" aria-hidden="true"><path d="M27 0C31 9 41 13 44 23S55 38 60 45s6 14 14 19 9 16 13 21 9 5 13 9V0Z" fill="#B7A78F"/><path d="M36 0c4 9 13 12 16 22s11 14 16 21 7 14 14 19 10 13 18 18M47 0c4 8 12 12 15 21s11 13 16 20 9 12 22 20M60 0c4 7 10 11 13 19s12 12 27 22" fill="none" stroke="#CBBDA7" stroke-width=".5"/><path d="M0 22l37-12M0 47l50-16M0 73l66-22M10 94L30 6M36 94L52 32M62 94l8-32" fill="none" stroke="#EBE6DC" stroke-width=".7"/></svg>'''
ARMA=f'''<!-- SECCION: arma -->
<section class="ct-arma ct-diagonal" id="arma" data-tema="claro"><div class="ct-arma__cab"><h2>Armá tu casa</h2><p>Elegí la zona, los ambientes y el piso. Te respondemos con lo más parecido que tengamos.</p></div>
<form><div class="ct-arma__op">
<fieldset><legend>¿Dónde?</legend><div class="ct-mapa">{MAPA}<span class="ct-mapa__rio" aria-hidden="true">Río de<br>la Plata</span>{''.join(f'<label style="--x:{x}%;--y:{y}%"><input type="radio" name="zona" value="{z}"{" checked" if z=="Bajo Belgrano" else ""}><i></i><span>{z}</span></label>' for z,x,y in ZONAS)}</div></fieldset>
<fieldset><legend>¿Cuántos ambientes?</legend><div class="ct-fichas">{''.join(f'<label class="ct-ficha"><input type="radio" name="ambientes" value="{n}"{" checked" if n==3 else ""}>{n} ambientes</label>' for n in (2,3,4))}</div></fieldset>
<fieldset><legend>¿Qué piso?</legend><div class="ct-fichas">{''.join(f'<label class="ct-ficha"><input type="radio" name="piso" value="{n}"{" checked" if i==0 else ""}><i style="--m:{c}"></i>{n.capitalize()}</label>' for i,(n,c) in enumerate((('travertino','#d3bd99'),('roble','#9a6b41'),('basalto','#3a3f42'))))}</div></fieldset>
<fieldset><legend>¿Qué no puede faltar?</legend><div class="ct-fichas">{''.join(f'<label class="ct-ficha"><input type="checkbox" name="extra" value="{v}">{t}</label>' for t,v in (('Cochera','cochera'),('Baulera','baulera'),('Terraza propia','terraza propia'),('Lugar para trabajar','lugar para trabajar')))}</div></fieldset>
</div><div class="ct-arma__vista"><div class="ct-maqueta" data-ruta="assets/img/"><img src="assets/img/d3-travertino.webp" width="1088" height="816" alt="Maqueta de 3 ambientes con piso de travertino, vista desde arriba" loading="lazy" decoding="async"></div>
<div class="ct-rotulo"><p data-resumen aria-live="polite">3 ambientes en Bajo Belgrano, con piso de travertino.</p><a class="ct-boton" data-wa href="{wa('Hola, armé mi casa en la web de Cantera: 3 ambientes en Bajo Belgrano, con piso de travertino.')}" target="_blank" rel="noopener">{WI}<span>Enviar por WhatsApp</span></a><p class="ct-nota-chica">Maqueta y mapa ilustrativos, sin escala. Las zonas y tipologías reales están {P('a confirmar')}.</p></div></div></form></section>
<!-- /SECCION: arma -->'''
ESP=[('pileta','Pileta cubierta','Agua larga para nadar de verdad, con el jardín del otro lado del vidrio.','Pileta cubierta con columnas de hormigón, pared de travertino y vegetación detrás del vidrio',''),('lobby','Hall de entrada','Lo primero que tocás al volver: piedra de un lado, madera del otro.','Hall de entrada de travertino con listones de madera y luz rasante','alta'),('terraza','Terraza común','Sombra a la tarde, ciudad a la noche.','Terraza con sillones y la ciudad encendida al fondo',''),('detalle','Balcones','El borde de cada losa se planta. El verde es parte de la fachada.','Balcones de travertino con plantas y parasoles de madera','')]
PASOS=[('Hablamos','Nos escribís y te preguntamos cómo vivís, no solo cuántos metros buscás.'),('Miramos planos','Te mostramos las unidades que encajan, con plano en mano y sin apuro.'),('Visitás la obra','Caminás el terreno o el piso terminado, a la hora en que pega el sol.'),('Reservás','Condiciones por escrito y tiempo para revisarlas con quien vos quieras.')]
INDEX=f'''{CORTE}
<!-- SECCION: origen -->
<section class="ct-origen" data-tema="oscuro"><div class="ct-origen__texto"><h2 class="ct-corre">Un edificio se nota en los bordes.</h2><p class="ct-corre" style="--d:2.5rem">En la junta de la piedra, en la sombra del balcón, en el silencio del palier. Ahí ponemos el tiempo.</p></div>
<figure><div class="ct-losas">{img('pileta',ESP[0][3])}</div><figcaption>Pileta cubierta. Imagen ilustrativa.</figcaption></figure></section>
<!-- /SECCION: origen -->
<!-- SECCION: cinta -->
<div class="ct-cinta" aria-hidden="true"><div class="ct-cinta__banda"><div class="ct-cinta__tira">{tira.format('')}{tira.format('')}</div></div></div>
<!-- /SECCION: cinta -->
<!-- SECCION: proyectos -->
<section class="ct-proyectos ct-diagonal" id="proyectos" data-tema="claro"><h2 class="ct-corre">Tres maneras de vivir Buenos Aires</h2>{''.join(obra(k,v,i) for i,(k,v) in enumerate(OBRAS.items()))}</section>
<!-- /SECCION: proyectos -->
{ARMA}
<!-- SECCION: espacios -->
<section class="ct-espacios" id="espacios" data-tema="claro" data-riel><div class="ct-espacios__cab"><h2>Lo que se comparte también es tu casa</h2><div class="ct-flechas"><button class="ct-flecha" type="button" aria-label="Espacio anterior">{FI}</button><button class="ct-flecha" type="button" aria-label="Espacio siguiente">{FL}</button></div></div>
<ul class="ct-riel" tabindex="0" aria-label="Espacios comunes">{''.join(f'<li class="{c}"><div class="ct-losas">{img(k,a,"(max-width: 767px) 80vw, 54rem")}</div><h3>{t}</h3><p>{d}</p></li>' for k,t,d,a,c in ESP)}</ul></section>
<!-- /SECCION: espacios -->
<!-- SECCION: camino -->
<section class="ct-camino ct-diagonal" data-tema="claro"><h2>Del primer mensaje a la reserva</h2><ol>{''.join(f'<li style="--i:{i}"><b aria-hidden="true">{i+1}</b><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(PASOS))}</ol></section>
<!-- /SECCION: camino -->
<!-- SECCION: notas -->
<section class="ct-notas" data-tema="claro"><div class="ct-notas__cab"><h2>Para leer antes de elegir</h2><a class="ct-enlace" href="notas.html">Todas las notas {FL}</a></div>{lista_notas('h3')}</section>
<!-- /SECCION: notas -->
<!-- SECCION: contacto -->
<section class="ct-contacto ct-diagonal" id="contacto" data-tema="oscuro"><div class="ct-contacto__txt"><h2>Hablemos de tu próxima casa</h2><p>Lo más rápido es WhatsApp. Si preferís, dejanos tus datos y te escribimos.</p><a class="ct-boton" href="{wa('Hola Cantera, quiero hacer una consulta.')}" target="_blank" rel="noopener">{WI}<span>Escribir por WhatsApp</span></a></div>
<form data-form><div class="ct-campo"><label for="f-nombre">Nombre</label><input id="f-nombre" name="nombre" autocomplete="name" required aria-describedby="e-nombre"><p class="ct-error" id="e-nombre" role="alert"></p></div>
<div class="ct-campo"><label for="f-contacto">Mail o teléfono</label><input id="f-contacto" name="contacto" required aria-describedby="e-contacto"><p class="ct-error" id="e-contacto" role="alert"></p></div>
<div class="ct-campo ancho"><label for="f-proyecto">Proyecto</label><select id="f-proyecto" name="proyecto"><option>Todavía no sé</option>{''.join(f"<option>{v['n']}, {v['z']}</option>" for v in OBRAS.values())}</select></div>
<div class="ct-campo ancho"><label for="f-mensaje">¿Qué estás buscando?</label><textarea id="f-mensaje" name="mensaje" rows="4" required aria-describedby="e-mensaje"></textarea><p class="ct-error" id="e-mensaje" role="alert"></p></div>
<button class="ct-boton" type="submit"><span>Enviar consulta</span></button><p class="ct-nota-chica">Demo: el envío está simulado y los datos no se guardan.</p></form></section>
<!-- /SECCION: contacto -->
<!-- SECCION: cierre -->
<section class="ct-cierre ct-diagonal" data-tema="oscuro">{img('terraza','')}<h2>¿En qué piso te imaginás?</h2><a class="ct-boton ct-boton--luz" href="{wa('Hola Cantera, quiero coordinar una visita.')}" target="_blank" rel="noopener">{WI}<span>Coordinar una visita</span></a></section>
<!-- /SECCION: cierre -->'''
PRE='<link rel="preload" as="image" href="assets/secuencia/d/000.webp" media="(min-width: 600px)" fetchpriority="high"><link rel="preload" as="image" href="assets/secuencia/m/000.webp" media="(max-width: 599px)" fetchpriority="high">\n'
pagina('index.html','Cantera | Desarrollos residenciales en Buenos Aires','Departamentos pensados desde el material, en Buenos Aires. Conocé los proyectos, armá tu casa y escribinos por WhatsApp.',INDEX,scripts=('secuencia','arma'),cab=PRE,tema='oscuro')
ks=list(OBRAS)
for i,(k,v) in enumerate(OBRAS.items()):
    s=ks[(i+1)%3]; g=''.join(f'<li class="{"alta" if DIM[x][1]>DIM[x][0] else ""}"><div class="ct-losas">{img(x,a,"80vw")}</div><h3>{t}</h3><p>{d}</p></li>' for x,t,d,a,_ in ESP if x in v['g'] or x=='pileta')
    pagina(f'proyecto-{k}.html',f'{v["n"]}, {v["z"]} | Cantera',v['c'],f'''<!-- SECCION: portada-proyecto -->
<section class="ct-portada" data-tema="oscuro"><p class="ct-miga"><a href="index.html#proyectos">Proyectos</a></p><h1>{v['n']}</h1><div class="ct-portada__sub"><p>{v['c']}</p><p>{v['z']}, Buenos Aires</p></div><div class="ct-losas">{img(k,v['alt'],lazy=False,extra=' style="object-position:50% 72%"')}</div></section>
<!-- /SECCION: portada-proyecto -->
<!-- SECCION: ficha -->
<section class="ct-ficha-obra" data-tema="claro"><div><h2>La idea</h2>{''.join(f'<p>{d}</p>' for d in v['d'])}<a class="ct-boton" href="{wa(f"Hola Cantera, quiero información sobre {v['n']}, en {v['z']}.")}" target="_blank" rel="noopener">{WI}<span>Consultar por {v['n']}</span></a></div>
<dl class="ct-datos">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in (('Zona',v['z']),('Dirección',P('A confirmar')),('Estado',P('A confirmar')),('Unidades',P('A confirmar')),('Superficies',P('A confirmar')),('Entrega',P('A confirmar')),('Financiación',P('A confirmar'))))}</dl></section>
<!-- /SECCION: ficha -->
<!-- SECCION: tipologias -->
<section class="ct-tipos ct-diagonal" data-tema="claro"><h2>Cómo se vive adentro</h2><ul>{''.join(f'<li><img src="assets/img/d{n}-{p}.webp" width="1088" height="816" alt="Maqueta de {n} ambientes con piso de {p}, vista desde arriba" loading="lazy" decoding="async"><h3>{n} ambientes</h3><p>Piso de {p}. Superficie {P("a confirmar")}</p></li>' for n,p in v['t'])}</ul></section>
<!-- /SECCION: tipologias -->
<!-- SECCION: espacios -->
<section class="ct-espacios" data-tema="claro" data-riel><div class="ct-espacios__cab"><h2>Los espacios comunes</h2><div class="ct-flechas"><button class="ct-flecha" type="button" aria-label="Espacio anterior">{FI}</button><button class="ct-flecha" type="button" aria-label="Espacio siguiente">{FL}</button></div></div><ul class="ct-riel" tabindex="0" aria-label="Espacios comunes">{g}</ul></section>
<!-- /SECCION: espacios -->
<a class="ct-sigue" data-tema="claro" href="proyecto-{s}.html"><span>Siguiente proyecto</span><strong>{OBRAS[s]['n']}</strong></a>''',tema='oscuro')
pagina('notas.html','Notas | Cantera','Guías breves para leer planos, elegir materiales y comprar en pozo con buena información.',f'<!-- SECCION: listado-notas -->\n<section class="ct-listado" data-tema="claro"><h1>Notas</h1>{lista_notas("h2")}</section>\n<!-- /SECCION: listado-notas -->',actual='notas.html')
kn=list(NOTAS)
for i,(k,n) in enumerate(NOTAS.items()):
    s=kn[(i+1)%3]; im=img(n['i'],'Imagen ilustrativa del proyecto Bosques',lazy=False) if n['i'] in DIM else f'<img src="assets/img/{n["i"]}.webp" width="1088" height="816" alt="Maqueta de departamento vista desde arriba" style="object-fit:contain;background:var(--c-tiza)">'
    pagina(f'nota-{k}.html',f'{n["t"]} | Cantera',n['b'],f'<!-- SECCION: nota -->\n<article class="ct-articulo" data-tema="claro"><p class="ct-miga"><a href="notas.html">Notas</a></p><h1>{n["t"]}</h1><p class="ct-bajada">{n["b"]}</p><div class="ct-losas">{im}</div>{n["c"]}<p style="margin-top:2.5rem"><a class="ct-boton" href="{wa("Hola Cantera, leí una nota en la web y tengo una consulta.")}" target="_blank" rel="noopener">{WI}<span>Hacer una consulta</span></a></p></article>\n<!-- /SECCION: nota -->\n<a class="ct-sigue" data-tema="claro" style="background:var(--c-arena)" href="nota-{s}.html"><span>Seguí leyendo</span><strong style="font-size:var(--t-xl)">{NOTAS[s]["t"]}</strong></a>')
open(OUT+'/assets/img/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" fill="#14100D"/><g fill="#D8CBB6" transform="translate(8 10)"><rect x="5" width="22" height="5"/><rect x="2" y="7.6" width="22" height="5"/><rect x="8" y="15.2" width="22" height="5"/><rect y="23" width="32" height="5"/></g></svg>')
print('ok')
open(OUT+'/assets/img/logo-cantera.svg','w').write(palabra(52).replace('<svg class="ct-palabra"','<svg xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"','').replace('currentColor','#6E5D4D'))
