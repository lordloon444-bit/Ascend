from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading, os

ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
server=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 edge=Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
 browser=p.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else str(edge) if edge.exists() else None,headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(f'http://127.0.0.1:{server.server_port}/index.html')
 page.locator('.mobile-nav [data-page="food"]').click()
 for name,expected in [('german_label',400),('english_label',400)]:
  page.locator('#foodAdd').click()
  page.get_by_role('button',name='From label photo').click()
  page.locator('.food-dialog input[type=file]').set_input_files(str(ROOT/'tests'/'fixtures'/(name+'.png')))
  page.get_by_role('button',name='Recognize label').click()
  page.wait_for_function("document.querySelector('.food-dialog-head')?.textContent.includes('Create product')",timeout=120000)
  calories=page.get_by_label('Calories (kcal)').input_value()
  assert abs(float(calories)-expected)<15,(name,calories,page.locator('.food-dialog').inner_text())
  assert page.locator('.food-preview').count()==1
  page.get_by_role('button',name='Cancel').click()
 assert not errors,errors
 print('PASS real English and German Tesseract OCR through the Food interface')
 browser.close()
server.shutdown()
