"""Tests NARRIX dans un vrai navigateur (Chromium). Prérequis : pip install playwright pillow."""
import io, json, os, subprocess, sys, time, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 3999
URL = f'http://localhost:{PORT}/'
srv = subprocess.Popen(['node', 'server.js'], cwd=ROOT, env={**os.environ, 'PORT': str(PORT)})
time.sleep(0.8)
tmp = tempfile.mkdtemp()
results = []

def check(name, cond):
    results.append(bool(cond))
    print(('OK    ' if cond else 'ECHEC ') + name)

def img(name, color, size=(600, 900)):
    p = os.path.join(tmp, name)
    Image.new('RGB', size, color).save(p)
    return p

def pixel(pg, x, y):
    return pg.evaluate(f"Array.from(document.getElementById('canvas').getContext('2d').getImageData({x},{y},1,1).data).slice(0,3)")

def stroke(pg, x1, y1, x2, y2):
    box = pg.locator('#canvas').bounding_box()
    w, h = pg.evaluate("[canvas.width, canvas.height]")
    at = lambda x, y: (box['x'] + x * box['width'] / w, box['y'] + y * box['height'] / h)
    pg.mouse.move(*at(x1, y1)); pg.mouse.down(); pg.mouse.move(*at(x2, y2), steps=8); pg.mouse.up()

def project(pg):
    pg.wait_for_function("document.getElementById('saveState').textContent.includes('Enregistré')")
    with pg.expect_download() as d:
        pg.click('#saveJson')
    return json.load(open(d.value.path()))

def pages(pg):
    return pg.locator('.thumb').count()

def is_red(c): return c[0] > 200 and c[1] < 60 and c[2] < 60
def is_dark(c): return max(c) < 80
def is_white(c): return min(c) > 240

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    pg = browser.new_context(viewport={'width': 1366, 'height': 850}, accept_downloads=True).new_page()
    errors = []
    pg.on('pageerror', lambda e: errors.append(str(e)))
    dialogs = []
    prompts = {'value': 'Encrage'}
    def on_dialog(d):
        dialogs.append(d.message)
        d.accept(prompts['value']) if d.type == 'prompt' else d.accept()
    pg.on('dialog', on_dialog)
    pg.goto(URL)

    stroke(pg, 100, 100, 300, 100)
    check('dessin au crayon', is_dark(pixel(pg, 200, 100)))
    pg.click('#undo'); check('annuler un trait', is_white(pixel(pg, 200, 100)))
    pg.click('#redo'); check('rétablir un trait', is_dark(pixel(pg, 200, 100)))
    pg.keyboard.press('Control+z'); check('Ctrl+Z', is_white(pixel(pg, 200, 100)))
    pg.keyboard.press('Control+y'); check('Ctrl+Y', is_dark(pixel(pg, 200, 100)))
    pg.click('#addPage'); check('ajout de page', pages(pg) == 2)
    pg.click('#undo'); check('annuler un ajout de page', pages(pg) == 1)
    pg.click('#redo'); check('rétablir un ajout de page', pages(pg) == 2)
    pg.click('#addLayer'); pg.click('#renameLayer')
    check('renommer un calque', 'Encrage' in pg.inner_text('#layers'))
    pg.click('#undo'); check('annuler un renommage', 'Encrage' not in pg.inner_text('#layers'))
    prompts['value'] = '<img src=x onerror="window.pwned=1">'
    pg.click('#renameLayer'); pg.wait_for_timeout(200)
    check('nom de calque jamais interprété en HTML', not pg.evaluate('!!window.pwned'))
    pg.click('#undo')

    # Importation : ordre naturel
    files = [img('Page 10.png', (0, 0, 255)), img('Page 2.png', (0, 255, 0)), img('Page 1.png', (255, 0, 0))]
    before = pages(pg)
    pg.set_input_files('#workFiles', files)
    pg.wait_for_function(f"document.querySelectorAll('.thumb').length === {before + 3}")
    names = [p['layers'][0]['items'][0]['sourceName'] for p in project(pg)['pages'][before:]]
    check('import de 3 pages en ordre naturel', names == ['Page 1.png', 'Page 2.png', 'Page 10.png'])
    pg.wait_for_timeout(300)
    check('page importée affichée', is_red(pixel(pg, 400, 565)))
    stroke(pg, 300, 565, 500, 565)
    pg.wait_for_timeout(300)
    check('un trait reste visible au-dessus de l’image importée', is_dark(pixel(pg, 400, 565)))
    pg.click('[data-tool=eraser]'); stroke(pg, 280, 565, 520, 565); pg.wait_for_timeout(200)
    check('la gomme efface la retouche sans blanchir l’original', is_red(pixel(pg, 400, 565)))
    pg.click('[data-tool=pen]')
    for i in (before + 1, before + 2, 0, before):
        pg.locator('.thumb').nth(i).click()
    pg.wait_for_timeout(300)
    check('navigation rapide : bonne image', is_red(pixel(pg, 400, 565)))
    pg.click('#pageRight')
    check('déplacer une page', project(pg)['pages'][before + 1]['layers'][0]['items'][0]['sourceName'] == 'Page 1.png')
    pg.click('#undo')
    check('annuler le déplacement', project(pg)['pages'][before]['layers'][0]['items'][0]['sourceName'] == 'Page 1.png')
    n = pages(pg); pg.click('#pageDelete'); check('supprimer une page', pages(pg) == n - 1)
    pg.click('#undo'); check('annuler la suppression', pages(pg) == n)

    # Persistance IndexedDB
    saved = project(pg)
    pg.reload(); pg.wait_for_function(f"document.querySelectorAll('.thumb').length === {n}")
    check('projet restauré après rechargement', project(pg) == saved)

    # Fichiers refusés et limites
    bad = os.path.join(tmp, 'notes.txt'); open(bad, 'w').write('x')
    pg.set_input_files('#workFiles', [bad]); pg.wait_for_timeout(200)
    check('format non pris en charge refusé', 'Formats' in dialogs[-1] and pages(pg) == n)
    fake = os.path.join(tmp, 'casse.png'); open(fake, 'w').write('pas une image')
    pg.set_input_files('#workFiles', [img('a.png', 'white'), fake]); pg.wait_for_timeout(400)
    check('image illisible : aucun import partiel', 'interrompue' in dialogs[-1] and pages(pg) == n)
    pg.set_input_files('#workFiles', [img(f'x{i}.png', 'white', (10, 10)) for i in range(31)]); pg.wait_for_timeout(300)
    check('plus de 30 fichiers refusés', '30' in dialogs[-1] and pages(pg) == n)
    big = os.path.join(tmp, 'gros.png'); open(big, 'wb').write(b'0' * (10 * 1024 * 1024 + 1))
    pg.set_input_files('#workFiles', [big]); pg.wait_for_timeout(300)
    check('fichier de plus de 10 Mo refusé', 'Limite' in dialogs[-1] and pages(pg) == n)
    pg.set_input_files('#workFiles', [img(f'lot {i:02}.png', (i * 8, 0, 0), (60, 90)) for i in range(30)])
    pg.wait_for_function(f"document.querySelectorAll('.thumb').length === {n + 30}")
    check('lot de 30 pages', True)
    pg.click('#undo'); check('annuler un import complet', pages(pg) == n)

    # Format et .NRX
    pg.select_option('#format', 'webtoon'); project(pg); pg.reload(); pg.wait_for_timeout(600)
    check('format de page conservé', pg.evaluate('canvas.height') == 1800)
    check('page webtoon entièrement visible', pg.evaluate("(()=>{const p=document.getElementById('paper').getBoundingClientRect(),s=document.getElementById('stage').getBoundingClientRect();return p.top>=s.top&&p.bottom<=s.bottom})()"))
    ref = project(pg)
    nrx = os.path.join(tmp, 'ref.nrx'); json.dump(ref, open(nrx, 'w'))
    pg.click('#newProject'); pg.fill('#newTitle', 'Autre'); pg.click('#createProject')
    check('nouveau projet', pages(pg) == 1)
    pg.set_input_files('#nrxFile', nrx); pg.wait_for_timeout(500)
    check('réouverture d’un fichier .NRX', project(pg) == ref)
    evil = json.loads(json.dumps(ref)); evil['pages'][0]['layers'][0]['items'] = [{'kind': 'image', 'src': 'https://example.com/x.png'}]
    p2 = os.path.join(tmp, 'evil.nrx'); json.dump(evil, open(p2, 'w'))
    pg.set_input_files('#nrxFile', p2); pg.wait_for_timeout(300)
    check('.NRX avec image distante refusé', 'impossible' in dialogs[-1] and project(pg) == ref)

    # Migration depuis la bêta 0.7 (localStorage)
    ctx = browser.new_context(accept_downloads=True); old = ctx.new_page()
    old.goto(URL + 'api/health')
    old.evaluate("""localStorage.setItem('narrix-beta-project', JSON.stringify({title:'Ancien 0.7',reading:'Vertical',pages:[{layers:[{name:'Calque 1',visible:true,opacity:1,items:[]}]},{layers:[{name:'Calque 1',visible:true,opacity:1,items:[]}]}]}))""")
    old.goto(URL); old.wait_for_timeout(800)
    check('projet 0.7 migré', old.input_value('#titleInput') == 'Ancien 0.7' and pages(old) == 2)
    old.reload(); old.wait_for_timeout(800)
    check('projet migré toujours présent', old.input_value('#titleInput') == 'Ancien 0.7' and old.evaluate("localStorage.getItem('narrix-beta-project')") is None)

    # Téléphone
    m = browser.new_context(viewport={'width': 390, 'height': 780}, has_touch=True, is_mobile=True).new_page()
    m.goto(URL); m.wait_for_timeout(500)
    check('outils accessibles sur téléphone', m.locator('[data-tool=pen]').is_visible())
    check('pas de débordement horizontal', m.evaluate('document.documentElement.scrollWidth <= innerWidth'))
    m.screenshot(path='/tmp/mobile.png'); pg.screenshot(path='/tmp/desktop.png')
    check('aucune erreur JavaScript', not errors)
    # Secours localStorage lorsque IndexedDB est indisponible
    fallback_ctx = browser.new_context(viewport={'width': 1366, 'height': 850}, accept_downloads=True)
    fallback_ctx.add_init_script("""Object.defineProperty(window, 'indexedDB', { configurable: true, value: { open() { throw new Error('IndexedDB désactivé pour le test'); } } });""")
    fallback_pg = fallback_ctx.new_page()
    fallback_errors = []
    fallback_pg.on('pageerror', lambda e: fallback_errors.append(str(e)))
    fallback_pg.goto(URL)
    stroke(fallback_pg, 120, 120, 320, 120)
    fallback_pg.wait_for_timeout(500)
    fallback_saved = fallback_pg.evaluate("localStorage.getItem('narrix-beta-project')")
    check('secours localStorage utilisé sans IndexedDB', bool(fallback_saved))
    fallback_pg.reload()
    fallback_pg.wait_for_timeout(500)
    check('projet conservé après rechargement sans IndexedDB', is_dark(pixel(fallback_pg, 220, 120)) and not fallback_errors)
    fallback_ctx.close()

    browser.close()

srv.terminate()
print(f'\n{sum(results)}/{len(results)} tests réussis', errors or '')
sys.exit(0 if all(results) else 1)
