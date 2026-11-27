"""Browser permission and stream cleanup checks; no physical camera required."""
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
    page=browser.new_page(viewport={'width':390,'height':844})
    page.add_init_script("""Object.defineProperty(navigator.mediaDevices,'getUserMedia',{configurable:true,value:()=>Promise.reject(new DOMException('Denied','NotAllowedError'))});""")
    page.goto(f'http://127.0.0.1:{server.server_port}/index.html')
    page.locator('.mobile-nav [data-page="food"]').click()
    page.locator('#foodScan').click()
    page.wait_for_function("document.querySelector('#foodScanStatus')?.textContent.includes('permission was denied')",timeout=15000)
    assert page.get_by_label('Barcode',exact=True).is_visible()
    page.evaluate("""() => {
      const canvas=document.createElement('canvas');canvas.width=8;canvas.height=8;
      const stream=canvas.captureStream(1);
      document.querySelector('#foodModal video').srcObject=stream;
      window.__foodTestTrack=stream.getVideoTracks()[0];
    }""")
    page.get_by_role('button',name='Close').click()
    assert page.evaluate("window.__foodTestTrack.readyState==='ended' && document.querySelector('#foodModal video')===null")
    print('PASS camera permission fallback and stream cleanup')
    browser.close()
server.shutdown()
