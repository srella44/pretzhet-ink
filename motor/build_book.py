"""Monta el libro con todas las fichas dibujadas (ejercicios/*.json) en el orden de datos/seleccion.json.
Uso:  python3 motor/build_book.py            -> salida/libro/Pretzhet_Ink_libro.pdf + vista PNG de la última página tocada
      python3 motor/build_book.py --tanda ID1,ID2,...   -> además, PDF solo con las páginas donde están esas fichas
      python3 motor/build_book.py --solo-extras         -> solo genera portada, interiores y contraportada (rápido)
"""
import json, os, sys, subprocess, glob, shutil, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'motor'))
from ficha_engine import book_page, render_svg, web_page

KICK = {
 'Calentamiento': ('Activa cabeza y balón.', 'Juegos para empezar la sesión con todos en movimiento y muchas decisiones desde el primer minuto.'),
 'Técnica y duelos': ('Gana tu duelo.', 'Pase, control, conducción, regate y 1 contra 1 con oposición y decisión.'),
 'Rondos': ('Pasa, muévete y mira.', 'Conservar con superioridad: apoyos, perfiles y pase antes de que llegue la presión.'),
 'Posesiones y juego de posición': ('Ten el balón con sentido.', 'Conservar y progresar con comodines, zonas, paredes y tercer hombre.'),
 'Superioridades': ('Fija y pasa.', 'Atacar con un jugador más: reconocer la ventaja y aprovecharla antes de que desaparezca.'),
 'Oleadas y transiciones': ('Cuando cambia el balón, cambias tú.', 'Ataques encadenados, contraataques y reacción tras pérdida.'),
 'Finalización': ('Llega y remata.', 'Tiro, remate y llegada al área con oposición y en competición.'),
 'Defensa y presión': ('Defiende juntos.', 'Presión, coberturas, temporización y línea defensiva.'),
 'Partidos y situaciones reales': ('Juega con reglas que enseñan.', 'Partidos y juegos reducidos con condiciones que provocan lo que se entrena.'),
 'Balón parado': ('Cada saque es una ocasión.', 'Córners, faltas y saques de banda trabajados como juego.'),
 'Porteros': ('El primer atacante, el último defensor.', 'Tareas específicas y porteros integrados en el juego.'),
}
ORDER = list(KICK)
BLOCKS_COLOR = {
 'Calentamiento': 'F28C28', 'Técnica y duelos': '1BA6A6', 'Rondos': 'F5C518',
 'Posesiones y juego de posición': '3B82F6', 'Superioridades': '7C4DCC',
 'Oleadas y transiciones': 'E2453C', 'Finalización': 'D6336C',
 'Defensa y presión': '4B5563', 'Partidos y situaciones reales': '2E9E5B',
 'Balón parado': 'B7791F', 'Porteros': '1F2937'}

def chrome_pdf(html_path, pdf_path):
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf_path}', f'file://{html_path}'], capture_output=True)

def overflow_report(html_paths):
    """Devuelve [(pagina, codigo, problema)] para fichas cuyo texto o título no caben."""
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return [('-', '-', 'playwright no disponible: revisa la vista a ojo')]
    out = []
    js = '''() => [...document.querySelectorAll('.card')].map(c => {
        const t = c.querySelector('.txt'), h = c.querySelector('h2'), hd = c.querySelector('header');
        const last = t.lastElementChild.getBoundingClientRect().bottom, cb = c.getBoundingClientRect().bottom; return [c.querySelector('.code').textContent, Math.round(last - cb), hd.scrollWidth - hd.clientWidth];
    })'''
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=shutil.which('google-chrome'), args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 794, 'height': 1123})
        for hp in html_paths:
            pg.goto('file://' + hp); pg.wait_for_timeout(150)
            for code, dt, dh in pg.evaluate(js):
                if dt > 2: out.append((os.path.basename(hp), code, f'texto no cabe ({dt}px de más)'))
                if dh > 2: out.append((os.path.basename(hp), code, f'título demasiado largo ({dh}px)'))
        b.close()
    return out

def build_extras(tmp, sel, ex):
    """Genera PDFs de portada, interiores (título, créditos, índice, táctica, cómo usar) y contraportada.
    Devuelve (front_pdfs, back_pdfs) como listas de rutas."""
    from build_extras import all_extras, back_cover

    # Calcular páginas por bloque para el índice
    block_pages = []
    page = 1
    for blk in ORDER:
        n = sum(1 for p in sel if p['blk'] == blk and p['id'] in ex)
        npages = math.ceil(n / 6) if n else 0
        if n > 0:
            block_pages.append((blk, BLOCKS_COLOR[blk], n, page, page + npages - 1))
            page += npages

    front_pdfs = []
    for name, html in all_extras(block_pages):
        hp = os.path.join(tmp, f'x_{name}.html')
        pp = os.path.join(tmp, f'x_{name}.pdf')
        open(hp, 'w').write(html)
        chrome_pdf(hp, pp)
        front_pdfs.append(pp)

    back_pdfs = []
    for name, html in back_cover():
        hp = os.path.join(tmp, f'x_{name}.html')
        pp = os.path.join(tmp, f'x_{name}.pdf')
        open(hp, 'w').write(html)
        chrome_pdf(hp, pp)
        back_pdfs.append(pp)

    return front_pdfs, back_pdfs

def main():
    sel = json.load(open(os.path.join(ROOT, 'datos', 'seleccion.json')))
    ex = {}
    for f in glob.glob(os.path.join(ROOT, 'ejercicios', '*.json')):
        e = json.load(open(f)); ex[e['id']] = e
    tanda = set(sys.argv[sys.argv.index('--tanda') + 1].split(',')) if '--tanda' in sys.argv else set()
    solo_extras = '--solo-extras' in sys.argv
    tmp = os.path.join(ROOT, 'salida', 'tmp'); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)

    # Generar páginas complementarias (portada, interiores, contraportada)
    print('Generando portada, interiores y contraportada…')
    front_pdfs, back_pdfs = build_extras(tmp, sel, ex)
    print(f'  {len(front_pdfs)} páginas delanteras + {len(back_pdfs)} contraportada')

    if solo_extras:
        # Solo montar un PDF con las extras para revisión rápida
        all_pdf = front_pdfs + back_pdfs
        out = os.path.join(ROOT, 'salida', 'libro', 'Pretzhet_Ink_extras.pdf')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        subprocess.run(['pdfunite'] + all_pdf + [out], check=True)
        # Vista PNG de la portada
        subprocess.run(['pdftoppm', '-r', '150', '-png', '-singlefile', front_pdfs[0],
                        os.path.join(ROOT, 'salida', 'libro', 'portada_vista')])
        shutil.rmtree(tmp, ignore_errors=True)
        print(f'Extras: {len(all_pdf)} páginas · {out}')
        return

    pages, tanda_pages, page_no, htmls = [], [], 0, []
    for blk in ORDER:
        ids = [p['id'] for p in sel if p['blk'] == blk and p['id'] in ex]
        n = 1
        for i in range(0, len(ids), 6):
            chunk = [ex[k] for k in ids[i:i + 6]]
            page_no += 1
            html = book_page(chunk, blk, KICK[blk][0], KICK[blk][1], page_no, start_n=n)
            hp = os.path.join(tmp, f'p{page_no:03d}.html'); open(hp, 'w').write(html)
            pp = os.path.join(tmp, f'p{page_no:03d}.pdf'); chrome_pdf(hp, pp)
            pages.append(pp); htmls.append(hp)
            if tanda & set(ids[i:i + 6]): tanda_pages.append(pp)
            n += len(chunk)
    # fichas de la tanda que no están en datos/seleccion.json (solo app): hojas de revisión aparte, fuera del libro
    in_sel = {p['id'] for p in sel}
    extra = [k for k in sorted(tanda) if k in ex and k not in in_sel]
    rev_no = 0
    for blk in ORDER:
        ids = [k for k in extra if ex[k]['bloque'] == blk]
        for i in range(0, len(ids), 6):
            rev_no += 1
            chunk = [ex[k] for k in ids[i:i + 6]]
            html = book_page(chunk, blk, 'Revisión de tanda · fuera del libro.', ' Fichas solo para la app (no están en la selección del libro).', 0, start_n=i + 1)
            hp = os.path.join(tmp, f'r{rev_no:03d}.html'); open(hp, 'w').write(html)
            pp = os.path.join(tmp, f'r{rev_no:03d}.pdf'); chrome_pdf(hp, pp)
            tanda_pages.append(pp); htmls.append(hp)
    if not pages:
        print('sin fichas'); return

    # Montar PDF completo: portada + interiores + ejercicios + contraportada
    all_pages = front_pdfs + pages + back_pdfs
    out = os.path.join(ROOT, 'salida', 'libro', 'Pretzhet_Ink_libro.pdf')
    subprocess.run(['pdfunite'] + all_pages + [out], check=True)
    if tanda_pages:
        tp = os.path.join(ROOT, 'salida', 'libro', 'ultima_tanda.pdf')
        subprocess.run(['pdfunite'] + tanda_pages + [tp] if len(tanda_pages) > 1 else ['cp', tanda_pages[0], tp], check=True)
        subprocess.run(['pdftoppm', '-r', '110', '-png', '-singlefile', tanda_pages[-1], os.path.join(ROOT, 'salida', 'libro', 'ultima_tanda_vista')])
    # Vista de la portada
    subprocess.run(['pdftoppm', '-r', '150', '-png', '-singlefile', front_pdfs[0],
                    os.path.join(ROOT, 'salida', 'libro', 'portada_vista')])
    # diagramas sueltos (web/app)
    os.makedirs(os.path.join(ROOT, 'salida', 'svg'), exist_ok=True)
    for k, e in ex.items():
        open(os.path.join(ROOT, 'salida', 'svg', f'{k}.svg'), 'w').write(render_svg(e['diagrama']))
    probs = overflow_report(htmls)
    with open(os.path.join(ROOT, 'estado', 'revision_maqueta.txt'), 'w') as fh:
        fh.write('\n'.join(' · '.join(x) for x in probs) or 'Sin problemas de espacio.')
    for x in probs: print('AVISO', *x)
    shutil.rmtree(tmp, ignore_errors=True)
    n_extras = len(front_pdfs) + len(back_pdfs)
    print(f'{page_no + n_extras} páginas ({n_extras} interiores + {page_no} ejercicios) · {len(ex)} fichas dibujadas · {out}')

if __name__ == '__main__':
    main()
