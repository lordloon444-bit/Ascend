"""Optional live integration check; requires network access."""
from playwright.sync_api import sync_playwright
from pathlib import Path

edge = Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else str(edge) if edge.exists() else None, headless=True, args=['--no-sandbox'])
    page = browser.new_page()
    page.goto('https://lordloon444-bit.github.io/Ascend/', wait_until='domcontentloaded')
    result = page.evaluate("""async () => {
      const search = await fetch('https://search.openfoodfacts.org/search?q=nutella&page_size=2').then(r => r.json());
      const code = search.hits?.[0]?.code;
      const product = await fetch('https://world.openfoodfacts.org/api/v2/product/' + code + '.json?fields=code,product_name,nutriments').then(r => r.json());
      return {hits: search.hits?.length, code, status: product.status, kcal: product.product?.nutriments?.['energy-kcal_100g']};
    }""")
    assert result['hits'] > 0 and result['status'] == 1 and result['kcal'] > 0, result
    scanner = page.evaluate("""async () => {
      const z = await import('https://cdn.jsdelivr.net/npm/@zxing/browser@0.2.1/+esm');
      return typeof z.BrowserMultiFormatOneDReader.prototype.decodeFromImageElement;
    }""")
    assert scanner == 'function', scanner
    print('PASS live browser search and product detail:', result)
    browser.close()
