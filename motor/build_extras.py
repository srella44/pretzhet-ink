"""Genera portada, contraportada y páginas interiores complementarias del libro.
Uso interno: lo llama build_book.py para montar el PDF completo."""
import os, base64, math, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BLOCKS = [
 ('Calentamiento', 'F28C28'), ('Técnica y duelos', '1BA6A6'), ('Rondos', 'F5C518'),
 ('Posesiones y juego de posición', '3B82F6'), ('Superioridades', '7C4DCC'),
 ('Oleadas y transiciones', 'E2453C'), ('Finalización', 'D6336C'),
 ('Defensa y presión', '4B5563'), ('Partidos y situaciones reales', '2E9E5B'),
 ('Balón parado', 'B7791F'), ('Porteros', '1F2937')]

KICK = {
 'Calentamiento': 'Juegos para empezar la sesión con todos en movimiento.',
 'Técnica y duelos': 'Pase, control, conducción, regate y 1 contra 1.',
 'Rondos': 'Conservar con superioridad: apoyos, perfiles y pase.',
 'Posesiones y juego de posición': 'Conservar y progresar con comodines y zonas.',
 'Superioridades': 'Atacar con un jugador más y aprovechar la ventaja.',
 'Oleadas y transiciones': 'Ataques encadenados, contraataques y reacción tras pérdida.',
 'Finalización': 'Tiro, remate y llegada al área con oposición.',
 'Defensa y presión': 'Presión, coberturas, temporización y línea defensiva.',
 'Partidos y situaciones reales': 'Partidos reducidos con condiciones que provocan lo que se entrena.',
 'Balón parado': 'Córners, faltas y saques de banda trabajados como juego.',
 'Porteros': 'Tareas específicas y porteros integrados en el juego.',
}

def _logo_b64():
    return base64.b64encode(open(os.path.join(ROOT, 'motor', 'logo.png'), 'rb').read()).decode()

def _base_style():
    return '''@page { size: A4; margin: 0 }
* { box-sizing: border-box; margin: 0; padding: 0 }
html, body { width: 210mm; height: 297mm; font-family: Inter, sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact }'''

# ── PORTADA ──────────────────────────────────────────────────────────────
def portada():
    logo = _logo_b64()
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #14213d; color: #fff; position: relative; overflow: hidden; display: flex; flex-direction: column; align-items: center; justify-content: center }}
.bg {{ position: absolute; inset: 0; overflow: hidden }}
.bg .circle {{ position: absolute; border-radius: 50%; border: 2.5mm solid rgba(255,255,255,.04) }}
.bg .c1 {{ width: 320mm; height: 320mm; top: -60mm; left: -80mm }}
.bg .c2 {{ width: 240mm; height: 240mm; bottom: -40mm; right: -60mm }}
.bg .c3 {{ width: 180mm; height: 180mm; top: 50mm; right: -30mm; border-color: rgba(242,140,40,.08) }}
.stripe {{ position: absolute; top: 0; left: 0; right: 0; height: 8mm; background: repeating-linear-gradient(90deg, #F28C28 0 9mm, transparent 9mm 12mm) }}
.stripe-b {{ position: absolute; bottom: 0; left: 0; right: 0; height: 8mm; background: repeating-linear-gradient(90deg, #E2453C 0 9mm, transparent 9mm 12mm) }}
.logo {{ width: 68mm; margin-bottom: 8mm; position: relative; z-index: 1 }}
.title {{ font-family: Anton; font-size: 56pt; letter-spacing: 1.5pt; text-align: center; line-height: 1; position: relative; z-index: 1 }}
.sub {{ font-size: 16pt; font-weight: 700; letter-spacing: 5pt; text-transform: uppercase; margin-top: 6mm; color: #F5C518; text-align: center; position: relative; z-index: 1 }}
.sub2 {{ font-size: 10pt; font-weight: 400; letter-spacing: 1.5pt; margin-top: 4mm; color: #c0c8d8; text-align: center; position: relative; z-index: 1 }}
.num {{ font-family: Anton; font-size: 120pt; color: rgba(255,255,255,.06); position: absolute; bottom: 24mm; left: 50%; transform: translateX(-50%); line-height: 1 }}
.badge {{ position: absolute; bottom: 42mm; background: linear-gradient(135deg,#F5C518,#F28C28); color: #14213d; font-weight: 800; font-size: 11pt; padding: 3mm 8mm; border-radius: 2mm; letter-spacing: .6pt; z-index: 1 }}
.author {{ position: absolute; bottom: 18mm; font-size: 10pt; font-weight: 700; letter-spacing: 2pt; color: #8a93a6; z-index: 1 }}
.field-lines {{ position: absolute; opacity: .04; bottom: 0; left: 50%; transform: translateX(-50%) }}
</style></head><body>
<div class="bg"><div class="circle c1"></div><div class="circle c2"></div><div class="circle c3"></div></div>
<div class="stripe"></div>
<div class="stripe-b"></div>
<img class="logo" src="data:image/png;base64,{logo}">
<div class="title">1000 EJERCICIOS<br>DE FÚTBOL BASE</div>
<div class="sub">EL BANCO COMPLETO DEL ENTRENADOR</div>
<div class="sub2">Táctica · Diagramas · Consignas de campo · App web con 3.333 ejercicios</div>
<div class="num">1000</div>
<div class="badge">11 BLOQUES · GUÍA TÁCTICA · DE PREBENJAMÍN A JUVENIL</div>
<div class="author">SERGIO RELLA</div>
<svg class="field-lines" width="300" height="200" viewBox="0 0 300 200"><rect x="10" y="10" width="280" height="180" fill="none" stroke="#fff" stroke-width="3"/><line x1="150" y1="10" x2="150" y2="190" stroke="#fff" stroke-width="3"/><circle cx="150" cy="100" r="40" fill="none" stroke="#fff" stroke-width="3"/></svg>
</body></html>'''

# ── TÍTULO ───────────────────────────────────────────────────────────────
def titulo():
    logo = _logo_b64()
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #f6f2ea; color: #14213d; display: flex; flex-direction: column; align-items: center; justify-content: center; position: relative }}
.logo {{ width: 52mm; margin-bottom: 10mm }}
h1 {{ font-family: Anton; font-size: 42pt; text-align: center; line-height: 1.08; letter-spacing: 1pt }}
h1 span {{ display: block; font-size: 22pt; color: #4B5563; letter-spacing: 3pt; margin-top: 3mm }}
.line {{ width: 40mm; height: 1mm; background: #F28C28; margin: 8mm 0 }}
.sub {{ font-size: 11pt; color: #4B5563; font-weight: 500; text-align: center; line-height: 1.6 }}
.app-info {{ font-size: 10pt; color: #14213d; font-weight: 500; text-align: center; line-height: 1.6; margin-top: 6mm; background: #fff; border-radius: 3mm; padding: 4mm 8mm; border-left: 1.2mm solid #F5C518; display: inline-block }}
.author {{ position: absolute; bottom: 36mm; font-family: Anton; font-size: 16pt; letter-spacing: 2pt; color: #14213d }}
.edit {{ position: absolute; bottom: 24mm; font-size: 9pt; color: #8a93a6; letter-spacing: 1.5pt }}
</style></head><body>
<img class="logo" src="data:image/png;base64,{logo}">
<h1>1000 EJERCICIOS<br>DE FÚTBOL BASE<span>EL BANCO COMPLETO DEL ENTRENADOR</span></h1>
<div class="line"></div>
<div class="sub">11 bloques temáticos · Guía táctica · Diagramas originales · Consignas de campo<br>Edad, nivel y espacio en cada ficha · De prebenjamín a juvenil</div>
<div class="app-info">Incluye acceso gratuito a la <b>app web</b> con los <b>3.333 ejercicios</b><br>del banco completo, con filtros por bloque, edad, nivel y formato.</div>
<div class="author">SERGIO RELLA</div>
<div class="edit">PRÈTZHÈT INK · EDITORIAL</div>
</body></html>'''

# ── CRÉDITOS ─────────────────────────────────────────────────────────────
def creditos():
    logo = _logo_b64()
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #f6f2ea; color: #14213d; padding: 30mm 24mm; font-size: 9pt; line-height: 1.65 }}
.logo {{ width: 32mm; margin-bottom: 10mm }}
h2 {{ font-family: Anton; font-size: 16pt; margin-bottom: 4mm }}
p {{ margin-bottom: 3mm; color: #4B5563 }}
.sep {{ width: 20mm; height: .6mm; background: #E2453C; margin: 6mm 0 }}
.bottom {{ position: absolute; bottom: 24mm; left: 24mm; right: 24mm; font-size: 8pt; color: #8a93a6; line-height: 1.6 }}
</style></head><body>
<img class="logo" src="data:image/png;base64,{logo}">
<h2>1000 Ejercicios de Fútbol Base</h2>
<p><b>Autor:</b> Sergio Rella</p>
<p><b>Editorial:</b> Prètzhèt Ink</p>
<div class="sep"></div>
<p>Los ejercicios de este libro proceden de fuentes públicas de entrenamiento de fútbol base, adaptados, redactados con palabras propias y con diagramas originales. Se citan autor y referencia en cada ficha.</p>
<p>Los diagramas tácticos son creaciones originales de Prètzhèt Ink. Todos los derechos sobre la selección, organización, diseño, maquetación y diagramas de este libro pertenecen al autor.</p>
<p>Este libro es de uso personal del autor y de sus compañeros entrenadores. No está destinado a la venta.</p>
<div class="sep"></div>
<p><b>App web complementaria:</b> el código de acceso personal incluido en este libro da acceso gratuito a la app web con los 3.333 ejercicios del banco completo, con filtros por bloque, edad, nivel y formato.</p>
<div class="bottom">
<p>© 2026 Sergio Rella · Prètzhèt Ink</p>
<p>Maquetación y motor de diagramas generados con ayuda de inteligencia artificial (Claude, Anthropic).</p>
</div>
</body></html>'''

# ── ÍNDICE ───────────────────────────────────────────────────────────────
def indice(block_pages):
    """block_pages: [(nombre_bloque, color_hex, n_ejercicios, pag_inicio, pag_fin)]"""
    rows = ''
    for name, color, n, p0, p1 in block_pages:
        desc = KICK.get(name, '')
        rows += f'''<tr>
<td class="dot" style="background:#{color}"></td>
<td class="bname">{name}</td>
<td class="bdesc">{desc}</td>
<td class="bcount">{n}</td>
<td class="bpage">{p0:03d}</td>
</tr>'''

    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #f6f2ea; color: #14213d; padding: 28mm 20mm 20mm; position: relative }}
h1 {{ font-family: Anton; font-size: 36pt; letter-spacing: 1pt; margin-bottom: 2mm }}
h1::after {{ content: ""; display: block; width: 24mm; height: 1.2mm; background: #F28C28; margin-top: 2mm }}
.intro {{ font-size: 9.5pt; color: #4B5563; margin-bottom: 10mm; line-height: 1.5 }}
table {{ width: 100%; border-collapse: collapse }}
tr {{ border-bottom: .3mm solid #e2dacb }}
td {{ padding: 4.5mm 2mm; vertical-align: middle }}
.dot {{ width: 5mm; border-radius: 50%; height: 0; padding-bottom: 5mm; flex: none }}
.bname {{ font-family: Anton; font-size: 13pt; letter-spacing: .3pt; white-space: nowrap }}
.bdesc {{ font-size: 8.2pt; color: #4B5563; padding-left: 4mm }}
.bcount {{ font-weight: 800; font-size: 9pt; text-align: center; white-space: nowrap; color: #4B5563 }}
.bpage {{ font-family: Anton; font-size: 14pt; text-align: right; letter-spacing: .5pt }}
.extra {{ position: absolute; bottom: 28mm; left: 20mm; right: 20mm }}
.extra table {{ font-size: 9pt }}
.extra td {{ padding: 2.5mm 2mm; color: #4B5563 }}
.extra .bname {{ font-family: Inter; font-size: 9.5pt; font-weight: 700 }}
.extra .bpage {{ font-size: 11pt }}
.foot {{ position: absolute; left: 20mm; right: 20mm; bottom: 12mm; display: flex; justify-content: space-between; font-size: 7pt; font-weight: 700; letter-spacing: .8pt; color: #8a93a6 }}
</style></head><body>
<h1>ÍNDICE</h1>
<p class="intro">1.000 ejercicios organizados en 11 bloques temáticos. Cada ficha incluye diagrama, montaje, reglas, puntuación y consigna de campo.</p>
<table>{rows}</table>
<div class="extra"><table>
<tr><td class="dot" style="background:#14213d"></td><td class="bname">Guía táctica</td><td class="bdesc">Principios de juego, sistemas, ataque, defensa y transiciones.</td><td class="bcount"></td><td class="bpage">T01</td></tr>
<tr><td class="dot" style="background:#F28C28"></td><td class="bname">Cómo usar este libro</td><td class="bdesc">Lectura de fichas, iconos y acceso a la app web.</td><td class="bcount"></td><td class="bpage">G01</td></tr>
</table></div>
<div class="foot"><span>PRÈTZHÈT INK · 1000 EJERCICIOS DE FÚTBOL BASE</span></div>
</body></html>'''

# ── TÁCTICA ──────────────────────────────────────────────────────────────
def _tac_base(title, page_n, content):
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #f6f2ea; color: #14213d; position: relative; overflow: hidden }}
.top {{ position: absolute; left: 0; right: 0; top: 0; height: 20mm; background: #14213d; display: flex; align-items: center; padding: 0 20mm }}
.top h1 {{ font-family: Anton; font-size: 24pt; color: #fff; letter-spacing: 1pt }}
.top .tag {{ background: #F28C28; color: #14213d; font-weight: 800; font-size: 8pt; padding: 1.5mm 4mm; border-radius: 1.5mm; margin-left: auto; letter-spacing: .6pt }}
.content {{ position: absolute; top: 24mm; left: 16mm; right: 16mm; bottom: 14mm; font-size: 9pt; line-height: 1.55; color: #1d2a45 }}
h2 {{ font-family: Anton; font-size: 16pt; color: #14213d; margin: 5mm 0 2mm; letter-spacing: .3pt }}
h2:first-child {{ margin-top: 0 }}
h3 {{ font-size: 10pt; font-weight: 800; color: #14213d; margin: 3mm 0 1mm }}
p {{ margin-bottom: 2.5mm }}
.cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4mm }}
.col {{ background: #fff; border-radius: 2mm; padding: 3mm 4mm; border-left: 1mm solid #3B82F6 }}
.col.red {{ border-color: #E2453C }}
.col.grn {{ border-color: #2E9E5B }}
.col.pur {{ border-color: #7C4DCC }}
.col.org {{ border-color: #F28C28 }}
.col.gry {{ border-color: #4B5563 }}
.col h3 {{ margin-top: 0 }}
.box {{ background: #fff; border-radius: 2mm; padding: 3.5mm 5mm; margin: 2mm 0; border-left: 1.2mm solid #F5C518 }}
.foot {{ position: absolute; left: 16mm; right: 16mm; bottom: 5mm; display: flex; justify-content: space-between; font-size: 6.6pt; font-weight: 800; letter-spacing: .9pt; color: #8a93a6 }}
.foot .pg {{ font-family: Anton; font-size: 11pt; color: #14213d }}
.form {{ display: inline-flex; align-items: center; gap: 1mm; background: #14213d; color: #fff; font-size: 7.5pt; font-weight: 700; padding: 1mm 2.5mm; border-radius: 1mm; margin: .5mm 1mm .5mm 0; white-space: nowrap }}
ul {{ padding-left: 5mm; margin-bottom: 2.5mm }}
li {{ margin-bottom: 1mm }}
.highlight {{ background: linear-gradient(transparent 60%, rgba(245,197,24,.3) 60%) }}
</style></head><body>
<div class="top"><h1>GUÍA TÁCTICA</h1><div class="tag">T{page_n:02d}</div></div>
<div class="content">{content}</div>
<div class="foot"><span>PRÈTZHÈT INK · GUÍA TÁCTICA</span><span class="pg">T{page_n:02d}</span></div>
</body></html>'''

def tactica_01():
    return _tac_base('Principios del juego', 1, '''
<h2>PRINCIPIOS DEL JUEGO</h2>
<p>El fútbol base se organiza alrededor de cuatro momentos. Cada ejercicio de este libro entrena uno o más de ellos. Reconocerlos ayuda a elegir la tarea adecuada para cada sesión.</p>

<div class="cols">
<div class="col">
<h3>⚽ ATAQUE ORGANIZADO</h3>
<p>El equipo tiene el balón y busca progresar. Objetivos: conservar, crear superioridad, llegar a finalizar.</p>
<p><b>Principios:</b> amplitud, profundidad, movilidad, apoyo, ritmo de juego.</p>
</div>
<div class="col red">
<h3>🛡 DEFENSA ORGANIZADA</h3>
<p>El rival tiene el balón. Objetivos: impedir la progresión, recuperar, proteger la portería.</p>
<p><b>Principios:</b> presión al balón, coberturas, basculación, repliegue, vigilancias.</p>
</div>
<div class="col grn">
<h3>⚡ TRANSICIÓN OFENSIVA</h3>
<p>Se recupera el balón. Los primeros segundos son clave: el rival está desorganizado.</p>
<p><b>Clave:</b> primer pase en profundidad, aprovechar los espacios antes de que cierren.</p>
</div>
<div class="col pur">
<h3>🔄 TRANSICIÓN DEFENSIVA</h3>
<p>Se pierde el balón. Reacción inmediata: presión tras pérdida o repliegue rápido.</p>
<p><b>Clave:</b> los 5 primeros segundos. Si no recuperas, organiza la defensa.</p>
</div>
</div>

<h2>PRINCIPIOS OFENSIVOS</h2>
<div class="cols">
<div class="col org">
<h3>Amplitud</h3>
<p>Ocupar toda la anchura del campo para abrir espacios interiores. Extremos y laterales bien abiertos.</p>
</div>
<div class="col">
<h3>Profundidad</h3>
<p>Jugar hacia delante cuando hay espacio. Desmarques de ruptura, pases al espacio, conducción en progresión.</p>
</div>
<div class="col grn">
<h3>Movilidad</h3>
<p>Los jugadores no paran: intercambio de posiciones, desmarques de apoyo y de ruptura. Dificultan la marca.</p>
</div>
<div class="col pur">
<h3>Apoyo</h3>
<p>Siempre al menos dos líneas de pase. Acercarse al poseedor para recibir o alejar al rival con movimientos.</p>
</div>
</div>

<h2>PRINCIPIOS DEFENSIVOS</h2>
<div class="cols">
<div class="col red">
<h3>Presión</h3>
<p>El jugador más cercano al balón va a achicar. Obliga al rival a mirar el balón, no los espacios.</p>
</div>
<div class="col gry">
<h3>Cobertura</h3>
<p>El compañero más próximo cubre por detrás. Si el presionante es superado, el que cubre actúa.</p>
</div>
<div class="col">
<h3>Basculación</h3>
<p>El bloque se desplaza lateralmente hacia el lado del balón. Se cierra el lado fuerte y se reduce el espacio.</p>
</div>
<div class="col org">
<h3>Repliegue</h3>
<p>Los jugadores que están por delante del balón vuelven por detrás. Reorganizar la defensa tras perder posesión.</p>
</div>
</div>
''')

def tactica_02():
    return _tac_base('Sistemas y formaciones', 2, '''
<h2>SISTEMAS DE JUEGO EN FÚTBOL BASE</h2>
<p>El sistema es el punto de partida, no una prisión. En fútbol base, importa más que todos entiendan los principios que memoricen una posición fija. Aquí van los sistemas más habituales según el formato de juego.</p>

<h3>Fútbol 7 (benjamín – alevín, 8–11 años)</h3>
<div class="cols">
<div class="col">
<h3><span class="form">1-3-1-2</span></h3>
<p>Portero, 3 defensas, 1 mediapunta, 2 delanteros. Clásico del fútbol 7: triángulo atrás que da salida, mediapunta que conecta y dos puntas con amplitud.</p>
</div>
<div class="col grn">
<h3><span class="form">1-2-3-1</span></h3>
<p>2 centrales, 3 en el medio (un ancla y dos interiores), 1 punta. Domina la posesión. Necesita interiores que lleguen al área.</p>
</div>
<div class="col pur">
<h3><span class="form">1-3-2-1</span></h3>
<p>3 atrás, 2 mediocampistas y 1 punta. Equilibrado. Los mediocampistas deben saber subir y bajar.</p>
</div>
<div class="col red">
<h3><span class="form">1-2-1-2-1</span></h3>
<p>«Rombo»: 2 centrales, pivote, 2 interiores, punta. Mucha presencia en el centro. Requiere amplitud de los centrales.</p>
</div>
</div>

<h3>Fútbol 11 (infantil – juvenil, 12–18 años)</h3>
<div class="cols">
<div class="col">
<h3><span class="form">1-4-3-3</span></h3>
<p>Referencia del fútbol formativo: línea de 4, trivote (un ancla, dos interiores) y tres arriba. Da amplitud, profundidad y es fácil de entender.</p>
</div>
<div class="col org">
<h3><span class="form">1-4-4-2</span></h3>
<p>Dos líneas de 4 y dos puntas. Sólido defensivamente. Necesita extremos que den amplitud y centrocampistas que lleguen.</p>
</div>
<div class="col grn">
<h3><span class="form">1-4-2-3-1</span></h3>
<p>Doble pivote, mediapunta, dos extremos y un punta. Equilibrio entre posesión y profundidad. Versátil para transiciones.</p>
</div>
<div class="col pur">
<h3><span class="form">1-3-5-2</span></h3>
<p>3 centrales, 5 en medio (con carrileros) y 2 puntas. Los carrileros deben recorrer toda la banda. Domina el centro del campo.</p>
</div>
</div>

<div class="box">
<h3>💡 En fútbol base, lo importante no es el sistema</h3>
<p>Es que cada jugador entienda <span class="highlight">dónde estar en cada momento del juego</span>: cuándo abrirse, cuándo acercarse, cuándo presionar. Los ejercicios de posesiones, superioridades y partidos condicionados son los que más trabajan esta comprensión.</p>
</div>

''')

def tactica_02b():
    return _tac_base('Claves por edad', 3, '''
<h2>CLAVES POR EDAD</h2>
<p>El sistema y los contenidos tácticos se adaptan a la edad y la madurez del grupo. Esta tabla resume los puntos clave de cada etapa. Las fichas del libro incluyen la edad recomendada y una adaptación por categorías.</p>

<div class="cols">
<div class="col org">
<h3>Prebenjamín (6–7 años)</h3>
<p><b>Formato:</b> Fútbol 5</p>
<p>Juego libre. Contacto con balón, regate, 1v1. No importa el sistema: que toquen y se diviertan. Las reglas deben ser mínimas y el juego debe fluir.</p>
<p><b>Prioridad:</b> que todos participen, que el balón esté siempre en juego, que se diviertan.</p>
</div>
<div class="col">
<h3>Benjamín (8–9 años)</h3>
<p><b>Formato:</b> Fútbol 7</p>
<p>Se introducen conceptos básicos: «no te quedes solo», «busca al compañero», «mira antes de recibir». Rondos y posesiones sencillas con superioridad clara.</p>
<p><b>Prioridad:</b> técnica individual con oposición, juegos de cooperación, primeros rondos.</p>
</div>
<div class="col grn">
<h3>Alevín (10–11 años)</h3>
<p><b>Formato:</b> Fútbol 7 / Fútbol 9</p>
<p>Se entrena la posesión con sentido: ocupar espacios, tercer hombre, amplitud. Se empieza a presionar en bloque. Las superioridades (2v1, 3v2) son el mejor formato para esta edad.</p>
<p><b>Prioridad:</b> posesión, superioridades, comprensión del juego, desmarque.</p>
</div>
<div class="col pur">
<h3>Infantil (12–13 años)</h3>
<p><b>Formato:</b> Fútbol 11</p>
<p>Se trabajan los cuatro momentos del juego. Táctica de equipo: presión, basculación, salida de balón, transiciones. Es la edad ideal para los partidos condicionados.</p>
<p><b>Prioridad:</b> juego de posición, transiciones, defensa en bloque, roles tácticos.</p>
</div>
</div>

<div class="cols">
<div class="col red">
<h3>Cadete (14–15 años)</h3>
<p><b>Formato:</b> Fútbol 11</p>
<p>Automatización de conceptos: las transiciones deben ser rápidas y sin indicación del entrenador. Oleadas exigentes con límite de tiempo. Partidos con muchas condiciones.</p>
<p><b>Prioridad:</b> intensidad, competitividad, automatismos, lectura del juego.</p>
</div>
<div class="col gry">
<h3>Juvenil (16–18 años)</h3>
<p><b>Formato:</b> Fútbol 11</p>
<p>Se busca la transferencia directa al partido. Situaciones reales de juego con oposición total. Análisis de vídeo como complemento. Las tareas deben exigir decisión rápida bajo presión.</p>
<p><b>Prioridad:</b> modelo de juego del equipo, situaciones reales, rendimiento.</p>
</div>
</div>

<div class="box">
<h3>💡 Las fichas se adaptan</h3>
<p>Cada ficha incluye la edad recomendada. Las variantes «más fácil» y «más difícil» permiten subir o bajar la exigencia. La sección de <span class="highlight">adaptación</span> indica ajustes concretos para cada categoría (espacio, número de jugadores, reglas).</p>
</div>
''')

def tactica_03():
    return _tac_base('Ataque y posesión', 4, '''
<h2>ATACAR CON EL BALÓN</h2>
<p>En fútbol base, el ataque se enseña por fases: primero conservar (rondos), después progresar (posesiones y superioridades) y finalmente finalizar. Cada bloque de este libro trabaja una fase.</p>

<h3>Fase 1: Conservar</h3>
<div class="box">
<p><b>Bloques:</b> Rondos · Posesiones<br>
<b>Objetivo:</b> no perder el balón bajo presión. Pase, control orientado, perfil correcto, visión periférica.</p>
</div>
<ul>
<li><b>Orientar el cuerpo</b> antes de recibir: mirar al campo, no al pasador.</li>
<li><b>Dos líneas de pase</b> siempre: si una está cortada, el poseedor tiene otra opción.</li>
<li><b>Jugar rápido</b> no es jugar a ciegas: si hay presión, un toque; si hay tiempo, levantar la cabeza.</li>
<li><b>Tercer hombre:</b> el que recibe el segundo pase es el que más daño hace, porque el rival ya se ha comprometido.</li>
</ul>

<h3>Fase 2: Progresar</h3>
<div class="box">
<p><b>Bloques:</b> Superioridades · Oleadas y transiciones<br>
<b>Objetivo:</b> llevar el balón hacia la portería rival superando líneas de presión.</p>
</div>
<ul>
<li><b>Fija y pasa:</b> el poseedor atrae al defensor y suelta antes del contacto.</li>
<li><b>Buscar la superioridad:</b> si hay 2v1, aprovecharla antes de que el rival recupere la igualdad.</li>
<li><b>Cambio de orientación:</b> cuando un lado está cerrado, cambiar al lado débil con pocos toques.</li>
<li><b>Conducción con sentido:</b> solo se conduce para avanzar, atraer o ganar tiempo. Si hay pase, se pasa.</li>
</ul>

<h3>Fase 3: Finalizar</h3>
<div class="box">
<p><b>Bloques:</b> Finalización · Oleadas y transiciones<br>
<b>Objetivo:</b> crear y convertir ocasiones de gol. Remate, llegada, centro y segunda jugada.</p>
</div>
<ul>
<li><b>Llegar al área:</b> los ejercicios de finalización incluyen siempre llegada, no solo tiro.</li>
<li><b>Remate variado:</b> empeine, interior, cabeza, volea. En fútbol base, que prueben todas.</li>
<li><b>Segunda jugada:</b> rechace del portero, rebote en el palo. Los que no tiran deben llegar.</li>
<li><b>Leer al portero:</b> si sale, picarla o pasarla; si se queda, colocarla lejos de él.</li>
</ul>

<h2>POSESIÓN CON SENTIDO</h2>
<div class="cols">
<div class="col">
<h3>Juego de posición</h3>
<p>Cada jugador tiene una zona. Se buscan pases entre líneas, paredes y tercer hombre. Los comodines dan superioridad.</p>
<p><b>Error habitual:</b> los niños se apilan. Hay que insistir en la <span class="highlight">ocupación racional del espacio</span>.</p>
</div>
<div class="col org">
<h3>Juego directo</h3>
<p>No todo es tiki-taka. A veces la mejor jugada es un pase largo al espacio o una transición rápida.</p>
<p><b>Cuándo:</b> cuando el rival presiona alto y deja espacio atrás, o tras recuperación con espacios abiertos.</p>
</div>
</div>
''')

def tactica_04():
    return _tac_base('Defensa y presión', 5, '''
<h2>DEFENDER EN EQUIPO</h2>
<p>En fútbol base, la defensa no es solo marcar: es entender cuándo presionar, cuándo esperar y cómo moverse juntos. Los mejores equipos formativos defienden como bloque.</p>

<h3>Tipos de presión</h3>
<div class="cols">
<div class="col red">
<h3>Presión alta</h3>
<p>Se presiona la salida de balón del rival, en su propio campo. El portero y los centrales son el primer objetivo.</p>
<p><b>Cuándo:</b> saque de meta, saque de portero, cuando el rival tiene mala salida.</p>
<p><b>Riesgo:</b> si te superan, dejas espacio atrás. Necesita coordinación y una señal clara.</p>
</div>
<div class="col gry">
<h3>Presión media</h3>
<p>Se espera al rival en medio campo. Se presiona cuando el balón llega a la zona central.</p>
<p><b>Cuándo:</b> el rival tiene buen juego corto. Se le deja salir y se le presiona donde hay más gente.</p>
</div>
<div class="col">
<h3>Bloque bajo</h3>
<p>El equipo se repliega cerca de su portería. Se defiende con líneas juntas y se busca el contraataque.</p>
<p><b>Cuándo:</b> el rival es superior con el balón o se va perdiendo y hay que aguantar.</p>
</div>
</div>

<h3>Claves defensivas en fútbol base</h3>
<div class="box">
<p><b>Presión al balón:</b> el más cercano va. No a por el jugador: al balón. Se baja el centro de gravedad, se pone de lado y se le lleva hacia la banda.</p>
</div>
<div class="box">
<p><b>Cobertura:</b> siempre hay un compañero por detrás del que presiona. Si lo superan, el que cubre actúa. Si no, acompaña.</p>
</div>
<div class="box">
<p><b>Basculación:</b> el bloque se mueve hacia el lado del balón. El lado contrario cierra por dentro, no se queda abierto.</p>
</div>
<div class="box">
<p><b>Línea defensiva:</b> los defensas mantienen la misma altura. Si uno sale, los demás acompañan. No se dejan huecos entre centrales.</p>
</div>

<h2>TRANSICIÓN DEFENSIVA</h2>
<p>Los primeros 5 segundos tras perder el balón son los más importantes:</p>
<div class="cols">
<div class="col red">
<h3>Opción 1: Presión tras pérdida</h3>
<p>Los jugadores más cercanos al balón presionan inmediatamente. Intentan recuperar antes de que el rival levante la cabeza.</p>
<p><b>Consigna:</b> «3 segundos para recuperar o replegar.»</p>
</div>
<div class="col gry">
<h3>Opción 2: Repliegue rápido</h3>
<p>Si no se puede presionar (pérdida lejana o pocos jugadores), todos bajan rápido a posiciones defensivas.</p>
<p><b>Consigna:</b> «Baja más rápido de lo que sube el balón.»</p>
</div>
</div>

<div class="box">
<h3>💡 En fútbol base</h3>
<p>Los niños tienden a quedarse mirando cuando pierden el balón. Los ejercicios de <span class="highlight">oleadas y transiciones</span> están diseñados exactamente para corregir esto: obliga a cambiar de rol sin parar.</p>
</div>
''')

def tactica_05():
    return _tac_base('Transiciones y contraataque', 6, '''
<h2>LAS TRANSICIONES</h2>
<p>El momento del cambio de posesión es el más decisivo del fútbol moderno. En fútbol base, entrenar las transiciones enseña a los jugadores a leer el juego y reaccionar sin que el entrenador tenga que decírselo.</p>

<h3>Transición ofensiva (recupero → ataco)</h3>
<div class="cols">
<div class="col grn">
<h3>Contraataque</h3>
<p>Recuperación y salida rápida al espacio. Pocos pases, verticalidad. El rival está descolocado: hay que aprovechar antes de que se reorganice.</p>
<ul>
<li>Primer pase hacia delante, al espacio.</li>
<li>Los de arriba arrancan antes de que llegue el balón.</li>
<li>Decisión rápida: si hay tiro, tiro; si no, pase al mejor colocado.</li>
</ul>
</div>
<div class="col">
<h3>Ataque rápido</h3>
<p>No tan directo como el contraataque: el equipo progresa rápido pero con más jugadores. 4–5 pases como máximo.</p>
<ul>
<li>El que recupera tiene opciones cortas y largas.</li>
<li>Los mediocampistas suben rápido para dar superioridad.</li>
<li>Si el rival cierra, se juega posesión; si deja espacios, se sigue rápido.</li>
</ul>
</div>
</div>

''')

def tactica_05b():
    return _tac_base('Transición defensiva y oleadas', 7, '''
<h2>TRANSICIÓN DEFENSIVA</h2>
<p>Los ejercicios de oleadas y transiciones en este libro están diseñados para que el jugador que pierde o finaliza se convierta inmediatamente en defensor. <b>Ningún jugador se queda mirando.</b></p>

<div class="cols">
<div class="col red">
<h3>Reacción inmediata</h3>
<p>Los primeros 3–5 segundos tras perder el balón son los más decisivos. Si no se recupera, se organiza la defensa.</p>
<p><b>Consigna:</b> «Pierdes, presionas. No recuperas, repliegas.»</p>
</div>
<div class="col gry">
<h3>Cambio de mentalidad</h3>
<p>El jugador que ataca y el que defiende son el mismo. Las oleadas enseñan esa dualidad porque no dan tiempo a pensar.</p>
<p><b>Consigna:</b> «Acabas de tirar. Ahora eres el último defensor.»</p>
</div>
</div>

<h2>OLEADAS: EL FORMATO ESTRELLA</h2>
<p>Las oleadas son secuencias de ataques encadenados donde un grupo ataca, otro defiende y se van rotando sin parar. Son el mejor formato para entrenar la transición porque:</p>
<ul>
<li>Obligan a <b>cambiar de rol</b> (atacante → defensor) sin tiempo de pensar.</li>
<li>El <b>ritmo es altísimo</b>: no hay pausas entre oleadas.</li>
<li>Se entrenan <b>situaciones reales</b>: 1vP, 2v1, 3v2… las mismas que se dan en un partido.</li>
<li>Los jugadores que esperan deben estar <b>preparados para entrar</b> en cuanto les toca.</li>
</ul>

<div class="cols">
<div class="col org">
<h3>Error típico 1</h3>
<p>El que acaba de tirar no transita a defensor. Se queda celebrando o caminando.</p>
<p><b>Corrección:</b> la oleada siguiente ya sale. Si no estás defendiendo, es gol fácil.</p>
</div>
<div class="col red">
<h3>Error típico 2</h3>
<p>Los que entran esperan la señal del entrenador.</p>
<p><b>Corrección:</b> la señal es el gol o la pérdida. Se sale a la carrera, no al trote.</p>
</div>
</div>

<h2>CÓMO ELEGIR EJERCICIOS DE TRANSICIÓN</h2>
<div class="cols">
<div class="col">
<h3>Para trabajar la reacción</h3>
<p>Oleadas rápidas (1vP → 2v1 → 3v2). Poco tiempo entre oleadas. El jugador que no reacciona deja en desventaja a su equipo.</p>
<p><b>Bloques:</b> Oleadas y transiciones, Finalización.</p>
</div>
<div class="col pur">
<h3>Para trabajar la decisión</h3>
<p>Partidos condicionados donde al perder el balón hay una regla especial (3 segundos para recuperar o punto para el rival).</p>
<p><b>Bloques:</b> Partidos y situaciones reales, Posesiones.</p>
</div>
</div>
''')

def tactica_06():
    return _tac_base('Planificación y sesión tipo', 8, '''
<h2>CÓMO MONTAR UNA SESIÓN</h2>
<p>Una sesión típica de fútbol base dura 60–90 minutos. Este libro está organizado para que puedas elegir ejercicios de cada fase y montar la sesión directamente.</p>

<div class="cols">
<div class="col org">
<h3>1. Calentamiento (10–15 min)</h3>
<p>Un juego del bloque <b>Calentamiento</b>: activación con balón, rondos sencillos o juegos de pillarse con decisiones.</p>
<p><b>Objetivo:</b> activar cuerpo y cabeza. Que todos toquen balón desde el primer minuto.</p>
</div>
<div class="col">
<h3>2. Técnica / Rondo (15–20 min)</h3>
<p>Un ejercicio de <b>Técnica y duelos</b> o un <b>Rondo</b>. Pase, control, conducción con oposición.</p>
<p><b>Objetivo:</b> mejorar la técnica individual en situaciones de juego, no analíticas.</p>
</div>
<div class="col grn">
<h3>3. Parte principal (20–25 min)</h3>
<p>El bloque que toque: <b>Posesiones</b>, <b>Superioridades</b>, <b>Oleadas</b>, <b>Finalización</b> o <b>Defensa</b>. Es el núcleo de la sesión.</p>
<p><b>Objetivo:</b> entrenar el contenido táctico del día con oposición real y decisiones.</p>
</div>
<div class="col pur">
<h3>4. Partido (20–25 min)</h3>
<p>Un <b>Partido condicionado</b> que refuerce el contenido trabajado. Con reglas que provoquen lo que se ha entrenado.</p>
<p><b>Objetivo:</b> transferir lo entrenado a una situación de juego real.</p>
</div>
</div>

<h2>CONSEJOS DE PLANIFICACIÓN</h2>
<div class="box">
<h3>📋 Adaptar a la edad</h3>
<p>Cada ficha incluye la edad recomendada y la adaptación por categorías. Usa las variantes «más fácil» y «más difícil» para ajustar al nivel real del grupo.</p>
</div>
<div class="box">
<h3>📋 Menos es más</h3>
<p>Es mejor hacer 3 ejercicios bien explicados y con tiempo suficiente que 6 a toda prisa. La repetición con variantes enseña más que el cambio constante.</p>
</div>
<div class="box">
<h3>📋 La consigna</h3>
<p>Cada ficha termina con una consigna: una frase corta que resume lo que el jugador debe recordar. Úsala al explicar el ejercicio y repítela durante la práctica. <span class="highlight">Una sola idea por ejercicio.</span></p>
</div>

''')

def tactica_06b():
    return _tac_base('Usar los bloques', 9, '''
<h2>USAR LOS BLOQUES</h2>
<p>Los 11 bloques del libro cubren todo el entrenamiento de fútbol base. Aquí van combinaciones de sesión según lo que quieras trabajar:</p>

<div class="cols">
<div class="col org">
<h3>Sesión de posesión</h3>
<p><b>Calentamiento:</b> Rondo sencillo (4v2, 5v2).</p>
<p><b>Técnica:</b> Pase-control con oposición.</p>
<p><b>Principal:</b> Posesión con comodines o juego de posición.</p>
<p><b>Partido:</b> Partido con regla de pases mínimos.</p>
</div>
<div class="col red">
<h3>Sesión de defensa</h3>
<p><b>Calentamiento:</b> Rondo con transición defensiva.</p>
<p><b>Técnica:</b> Duelos 1v1 defensivos.</p>
<p><b>Principal:</b> Presión en bloque, basculación o línea.</p>
<p><b>Partido:</b> Partido con pressing alto o medio.</p>
</div>
<div class="col grn">
<h3>Sesión de finalización</h3>
<p><b>Calentamiento:</b> Juego de activación con tiro.</p>
<p><b>Técnica:</b> Remate variado con oposición.</p>
<p><b>Principal:</b> Oleadas con finalización o centros y remates.</p>
<p><b>Partido:</b> Partido a dos porterías con zonas de tiro.</p>
</div>
<div class="col pur">
<h3>Sesión de transiciones</h3>
<p><b>Calentamiento:</b> Rondo con transición ofensiva.</p>
<p><b>Técnica:</b> Conducción y cambio de ritmo.</p>
<p><b>Principal:</b> Oleadas encadenadas (1vP → 2v1 → 3v2).</p>
<p><b>Partido:</b> Partido con transición obligada.</p>
</div>
</div>

<div class="cols">
<div class="col">
<h3>Sesión de superioridades</h3>
<p><b>Calentamiento:</b> Juego de pases con ventaja.</p>
<p><b>Técnica:</b> Pared y desmarque.</p>
<p><b>Principal:</b> Superioridades progresivas (2v1 → 3v2 → 4v3).</p>
<p><b>Partido:</b> Partido con comodines que dan superioridad.</p>
</div>
<div class="col gry">
<h3>Sesión mixta (competitiva)</h3>
<p><b>Calentamiento:</b> Juego de activación con puntuación.</p>
<p><b>Técnica:</b> Duelos por puntos.</p>
<p><b>Principal:</b> Partido condicionado con varias reglas.</p>
<p><b>Partido:</b> Partido libre o torneo de equipos.</p>
</div>
</div>

<div class="box">
<h3>💡 Combinaciones infinitas</h3>
<p>Con 1.000 fichas en 11 bloques, puedes montar más de un año de sesiones sin repetir ejercicio. Usa la app web para filtrar por bloque, edad y formato y encontrar exactamente lo que necesitas para cada sesión.</p>
</div>
''')

# ── CÓMO USAR / CÓDIGO WEB ──────────────────────────────────────────────
def como_usar():
    logo = _logo_b64()
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #f6f2ea; color: #14213d; position: relative; overflow: hidden }}
.top {{ position: absolute; left: 0; right: 0; top: 0; height: 20mm; background: #14213d; display: flex; align-items: center; padding: 0 20mm }}
.top h1 {{ font-family: Anton; font-size: 24pt; color: #fff; letter-spacing: 1pt }}
.top .tag {{ background: #2E9E5B; color: #fff; font-weight: 800; font-size: 8pt; padding: 1.5mm 4mm; border-radius: 1.5mm; margin-left: auto; letter-spacing: .6pt }}
.content {{ position: absolute; top: 24mm; left: 16mm; right: 16mm; bottom: 14mm; font-size: 9pt; line-height: 1.55 }}
h2 {{ font-family: Anton; font-size: 16pt; margin: 5mm 0 2mm; letter-spacing: .3pt }}
h2:first-child {{ margin-top: 0 }}
h3 {{ font-size: 10pt; font-weight: 800; margin: 3mm 0 1mm }}
p {{ margin-bottom: 2.5mm }}
.card-demo {{ background: #fff; border-radius: 3mm; padding: 5mm; margin: 3mm 0; box-shadow: 0 .5mm 2mm rgba(20,33,61,.1); display: grid; grid-template-columns: auto 1fr; gap: 4mm; align-items: start }}
.card-demo .num {{ width: 10mm; height: 10mm; background: #F5C518; border-radius: 1.5mm; display: flex; align-items: center; justify-content: center; font-family: Anton; font-size: 16pt; color: #14213d }}
.card-demo .fields {{ font-size: 8.5pt; line-height: 1.6 }}
.card-demo b {{ color: #14213d }}
.icon-row {{ display: flex; gap: 6mm; margin: 3mm 0; flex-wrap: wrap }}
.icon-item {{ display: flex; align-items: center; gap: 2mm; font-size: 8.5pt; font-weight: 700 }}
.icon-item .ico {{ width: 7mm; height: 7mm; background: #14213d; border-radius: 1mm; display: flex; align-items: center; justify-content: center }}
.icon-item .ico svg {{ width: 4mm; height: 4mm; color: #fff }}
.sep {{ width: 30mm; height: .8mm; background: #F28C28; margin: 5mm 0 }}
.code-box {{ background: #14213d; color: #fff; border-radius: 4mm; padding: 8mm; text-align: center; margin: 5mm 0 }}
.code-box h2 {{ color: #F5C518; margin-bottom: 3mm }}
.code-box .code {{ font-family: 'Courier New', monospace; font-size: 28pt; font-weight: 800; letter-spacing: 4pt; color: #fff; background: rgba(255,255,255,.1); padding: 3mm 8mm; border-radius: 3mm; display: inline-block; margin: 3mm 0; border: .5mm dashed rgba(255,255,255,.3) }}
.code-box p {{ font-size: 9pt; color: #dfe5f0; margin-bottom: 2mm }}
.code-box .url {{ font-size: 11pt; font-weight: 800; color: #F5C518; letter-spacing: .5pt }}
.steps {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3mm; margin: 3mm 0 }}
.step {{ background: #fff; border-radius: 2mm; padding: 3mm 4mm; text-align: center }}
.step .n {{ font-family: Anton; font-size: 20pt; color: #3B82F6 }}
.step p {{ font-size: 8pt; margin: 0 }}
.foot {{ position: absolute; left: 16mm; right: 16mm; bottom: 5mm; display: flex; justify-content: space-between; font-size: 6.6pt; font-weight: 800; letter-spacing: .9pt; color: #8a93a6 }}
.foot .pg {{ font-family: Anton; font-size: 11pt; color: #14213d }}
</style></head><body>
<div class="top"><h1>CÓMO USAR ESTE LIBRO</h1><div class="tag">GUÍA</div></div>
<div class="content">
<h2>LECTURA DE FICHAS</h2>
<p>Cada ficha del libro contiene todo lo necesario para montar el ejercicio en campo:</p>

<div class="card-demo">
<div class="num">01</div>
<div class="fields">
<b>Número y título</b> · Nombre corto del ejercicio<br>
<b>Formato</b> · Estructura de juego (4v2, 3v3+2C, 1vP…)<br>
<b>Diagrama</b> · Vista aérea con jugadores, flechas y zonas<br>
<b>Edad · Nivel · Jugadores · Espacio</b> · Datos rápidos<br>
<b>Montaje</b> · Cómo preparar el ejercicio: espacio, material, colocación<br>
<b>Juego</b> · Desarrollo: qué hace cada uno, reglas, rotaciones<br>
<b>Punto</b> · Sistema de puntuación o condición de victoria<br>
<b>Consigna</b> · La frase clave para los jugadores
</div>
</div>

<h3>Iconos del diagrama</h3>
<div class="icon-row">
<div class="icon-item"><span style="display:inline-block;width:5mm;height:3mm;background:#f7c51e;border-radius:50%;border:.4mm solid #3a2a00"></span> Atacante</div>
<div class="icon-item"><span style="display:inline-block;width:5mm;height:3mm;background:#2f5bd6;border-radius:50%;border:.4mm solid #0b1b4a"></span> Defensor</div>
<div class="icon-item"><span style="display:inline-block;width:5mm;height:3mm;background:#e2453c;border-radius:50%;border:.4mm solid #4a0d0a"></span> 2.º equipo</div>
<div class="icon-item"><span style="display:inline-block;width:5mm;height:3mm;background:#f4f4f4;border-radius:50%;border:.4mm solid #333"></span> Comodín</div>
<div class="icon-item">→ Pase</div>
<div class="icon-item">⇢ Desplazamiento</div>
<div class="icon-item">∿ Conducción</div>
</div>

<div class="sep"></div>

<h2>APP WEB · 3.333 EJERCICIOS</h2>
<p>Al comprar este libro tienes acceso gratuito a la <b>app web con los 3.333 ejercicios del banco completo</b>. La app incluye todos los datos ampliados: objetivo, variantes, adaptaciones por edad, series, duración y fuente original.</p>

<div class="steps">
<div class="step"><div class="n">1</div><p>Entra en la web con la dirección de abajo</p></div>
<div class="step"><div class="n">2</div><p>Introduce el código de acceso</p></div>
<div class="step"><div class="n">3</div><p>Busca por bloque, edad, nivel o formato</p></div>
</div>

<div class="code-box">
<h2>🔑 TU CÓDIGO DE ACCESO</h2>
<div class="code">PIK-DRAKO</div>
<p>Introduce este código en la app web para desbloquear todos los ejercicios.</p>
<div class="url">pretzhet-ink.app</div>
<p style="font-size:7.5pt;margin-top:3mm;color:#8a93a6">Código personal e intransferible. Válido para un dispositivo. Si necesitas otro código, contacta con el autor.</p>
</div>
</div>
<div class="foot"><span>PRÈTZHÈT INK · 1000 EJERCICIOS DE FÚTBOL BASE</span><span class="pg">G01</span></div>
</body></html>'''

# ── CONTRAPORTADA ────────────────────────────────────────────────────────
def contraportada():
    logo = _logo_b64()
    # Build block pills
    pills = ''
    for name, color in BLOCKS:
        pills += f'<span class="pill" style="background:#{color};color:{"#14213d" if _lum(color) > 150 else "#fff"}">{name}</span>'

    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
{_base_style()}
body {{ background: #14213d; color: #fff; position: relative; overflow: hidden; display: flex; flex-direction: column; align-items: center; justify-content: center }}
.bg {{ position: absolute; inset: 0 }}
.bg .circle {{ position: absolute; border-radius: 50%; border: 2mm solid rgba(255,255,255,.03) }}
.bg .c1 {{ width: 280mm; height: 280mm; bottom: -80mm; right: -80mm }}
.bg .c2 {{ width: 200mm; height: 200mm; top: -40mm; left: -50mm }}
.stripe {{ position: absolute; bottom: 0; left: 0; right: 0; height: 6mm; background: repeating-linear-gradient(90deg, #F28C28 0 9mm, transparent 9mm 12mm) }}
.wrap {{ position: relative; z-index: 1; max-width: 150mm; text-align: center }}
.logo {{ width: 42mm; margin-bottom: 8mm }}
h1 {{ font-family: Anton; font-size: 28pt; letter-spacing: 1pt; margin-bottom: 2mm }}
.tagline {{ font-size: 13pt; font-weight: 700; letter-spacing: 3pt; text-transform: uppercase; color: #F5C518; margin-bottom: 5mm }}
.desc {{ font-size: 10.5pt; line-height: 1.65; color: #dfe5f0; margin-bottom: 8mm }}
.pills {{ display: flex; flex-wrap: wrap; gap: 2mm; justify-content: center; margin-bottom: 10mm }}
.pill {{ font-size: 7.5pt; font-weight: 800; padding: 1.5mm 3.5mm; border-radius: 1.2mm; white-space: nowrap; letter-spacing: .3pt }}
.stats {{ display: flex; gap: 10mm; justify-content: center; margin-bottom: 8mm }}
.stat {{ text-align: center }}
.stat .n {{ font-family: Anton; font-size: 32pt; color: #F5C518; line-height: 1 }}
.stat .l {{ font-size: 7.5pt; color: #8a93a6; letter-spacing: 1pt; font-weight: 700 }}
.app {{ font-size: 9pt; color: #8a93a6; margin-top: 4mm }}
.app b {{ color: #F5C518 }}
.author {{ position: absolute; bottom: 16mm; font-size: 8.5pt; color: #8a93a6; letter-spacing: 1.5pt; font-weight: 700; z-index: 1 }}
</style></head><body>
<div class="bg"><div class="circle c1"></div><div class="circle c2"></div></div>
<div class="stripe"></div>
<div class="wrap">
<img class="logo" src="data:image/png;base64,{logo}">
<h1>1000 EJERCICIOS DE FÚTBOL BASE</h1>
<p class="tagline">El banco completo del entrenador</p>
<p class="desc">Más que un libro de ejercicios: un banco de recursos para todo el año. 1.000 fichas listas para el campo con diagrama, montaje, reglas y consigna. 6 páginas de táctica. 11 bloques de prebenjamín a juvenil. Y acceso a la app web con los 3.333 ejercicios del banco completo.</p>
<div class="pills">{pills}</div>
<div class="stats">
<div class="stat"><div class="n">1000</div><div class="l">EJERCICIOS</div></div>
<div class="stat"><div class="n">11</div><div class="l">BLOQUES</div></div>
<div class="stat"><div class="n">175</div><div class="l">PÁGINAS</div></div>
</div>
<p class="app">Incluye acceso gratuito a la <b>app web</b> con los 3.333 ejercicios del banco completo.</p>
</div>
<div class="author">PRÈTZHÈT INK · SERGIO RELLA</div>
</body></html>'''

def _lum(hexc):
    r, g, b = int(hexc[:2], 16), int(hexc[2:4], 16), int(hexc[4:], 16)
    return 0.299*r + 0.587*g + 0.114*b

# ── API PÚBLICA ──────────────────────────────────────────────────────────
def all_extras(block_pages):
    """Devuelve lista de (nombre, html_string) en orden del libro."""
    return [
        ('portada', portada()),
        ('como_usar', como_usar()),
        ('titulo', titulo()),
        ('indice', indice(block_pages)),
        ('tactica_01', tactica_01()),
        ('tactica_02', tactica_02()),
        ('tactica_02b', tactica_02b()),
        ('tactica_03', tactica_03()),
        ('tactica_04', tactica_04()),
        ('tactica_05', tactica_05()),
        ('tactica_05b', tactica_05b()),
        ('tactica_06', tactica_06()),
        ('tactica_06b', tactica_06b()),
    ]

def back_cover():
    return ('contraportada', contraportada())
