"""Food search, live quantities, and target feedback reported by the user."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
import os
import threading

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
server = ThreadingHTTPServer(('127.0.0.1', 0), SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}/index.html'

with sync_playwright() as playwright:
    edge = Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    browser = playwright.chromium.launch(
        executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else str(edge) if edge.exists() else None,
        headless=True, args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(url)
    assert [button.get_attribute('data-page') for button in page.locator('.mobile-nav button').all()][:4] == ['daily', 'food', 'fitness', 'journal']
    assert 'A clear view of what is ready' not in page.locator('#page-daily').inner_text()
    page.locator('.mobile-nav [data-page="food"]').click()
    page.locator('[data-food-tab="discover"]').click()
    page.get_by_label('Find food').fill('onion')
    page.wait_for_timeout(350)
    first = page.locator('.food-product').first
    assert 'Onion, raw' in first.inner_text()
    assert '40 kcal / 100 g' in first.inner_text()
    first.get_by_role('button', name='Log', exact=True).click()
    assert '40 kcal' in page.locator('.food-log-preview').inner_text()
    page.get_by_label('Quantity').fill('70')
    assert '28 kcal' in page.locator('.food-log-preview').inner_text()
    assert '0.8 g' in page.locator('.food-log-preview').inner_text()
    page.get_by_role('button', name='Log food').click()
    assert page.locator('.food-cal-card.status-yellow').count() == 1
    assert 'Onion, raw' in page.locator('.food-entry').first.inner_text()
    page.locator('[data-food-tab="goals"]').click()
    calorie = page.locator('#foodContent .food-field').filter(has_text='Calories').first
    calorie.locator('input[type="number"]').fill('32')
    page.get_by_role('button', name='Save targets').click()
    assert page.locator('.food-cal-card.status-green').count() == 1
    page.locator('#foodContent .food-field').filter(has_text='Calories').first.locator('input[type="number"]').fill('25')
    page.get_by_role('button', name='Save targets').click()
    assert page.locator('.food-cal-card.status-red').count() == 1
    protein = page.locator('#foodContent .food-field').filter(has_text='Protein').first
    protein.locator('input[type="checkbox"]').check()
    protein.locator('input[type="number"]').fill('0.5')
    page.get_by_role('button', name='Save targets').click()
    assert page.locator('.food-macro-card.status-green').count() >= 1

    def missing_food(route):
        if '/api/v2/product/' in route.request.url:
            payload = {'status': 1, 'product': {'code': '1234567890123', 'product_name': 'Unknown onion product', 'nutriments': {}}}
        else:
            payload = {'hits': [{'code': '1234567890123', 'product_name': 'Unknown onion product'}]}
        route.fulfill(status=200, content_type='application/json', body=json.dumps(payload), headers={'Access-Control-Allow-Origin': '*'})

    page.route('https://search.openfoodfacts.org/**', missing_food)
    page.route('https://world.openfoodfacts.org/**', missing_food)
    page.locator('[data-food-tab="discover"]').click()
    page.get_by_label('Find food').fill('Unknown onion product')
    page.get_by_role('button', name='Search', exact=True).click()
    page.wait_for_function("document.querySelector('#foodResults').textContent.includes('Unknown onion product')", timeout=12000)
    page.locator('.food-product').filter(has_text='Unknown onion product').get_by_role('button', name='Log', exact=True).click()
    assert page.get_by_text('Calories are missing for this product').is_visible()
    assert page.get_by_role('button', name='Log food').is_disabled()
    assert page.get_by_role('button', name='Add nutrition details').is_visible()
    page.get_by_role('button', name='Add nutrition details').click()
    page.get_by_label('Calories (kcal)').fill('42')
    page.get_by_label('Protein (g)').fill('1')
    page.get_by_label('Carbohydrates (g)').fill('8')
    page.get_by_label('Fat (g)', exact=True).fill('0.2')
    page.get_by_role('button', name='Save product').click()
    assert '42 kcal' in page.locator('.food-log-preview').inner_text()
    assert page.get_by_role('button', name='Log food').is_enabled()
    assert not errors, errors
    browser.close()
server.shutdown()
print('PASS everyday foods, live onion preview, target colors, and missing nutrition')
