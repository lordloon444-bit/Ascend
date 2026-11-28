from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading, json, os

ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
server=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/index.html'
errors=[]
with sync_playwright() as p:
 edge=Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
 browser=p.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else str(edge) if edge.exists() else None,headless=True,args=['--no-sandbox'])
 context=browser.new_context(viewport={'width':390,'height':844})
 page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
 def off_route(route):
  request=route.request.url
  if 'search.openfoodfacts.org/search?' in request:
   payload={'hits':[{'code':'3017620422003','product_name':'Hazelnut Spread','brands':['xx:Example']}]}
  else:
   payload={'status':1,'product':{'code':'3017620422003','product_name':'Hazelnut Spread','brands':'Example','nutriments':{'energy-kcal_100g':550,'proteins_100g':6,'carbohydrates_100g':57,'fat_100g':32}}}
  route.fulfill(status=200,content_type='application/json',body=json.dumps(payload),headers={'Access-Control-Allow-Origin':'*'})
 page.route('https://world.openfoodfacts.org/**',off_route)
 page.route('https://search.openfoodfacts.org/**',off_route)
 page.goto(url,wait_until='load')
 assert page.locator('#page-daily.active').count()==1
 page.locator('.mobile-nav [data-page="food"]').click()
 assert page.locator('#page-food.active').count()==1
 assert page.locator('.food-meal-toggle[aria-expanded="false"]').count()==4
 page.get_by_role('button',name='Breakfast').click()
 assert page.locator('.food-meal[data-meal="Breakfast"] .food-meal-toggle').get_attribute('aria-expanded')=='true'
 page.locator('.mobile-nav [data-page="daily"]').click()
 page.locator('.mobile-nav [data-page="food"]').click()
 assert page.locator('.food-meal-toggle[aria-expanded="false"]').count()==4
 assert page.locator('#foodOverview').inner_text().find('1,600')>=0
 page.locator('#foodAdd').click()
 page.get_by_role('button',name='New product').click()
 page.get_by_label('Product name').fill('Homemade oats')
 page.get_by_label('Barcode',exact=True).fill('0012345678905')
 page.get_by_label('Calories (kcal)').fill('400')
 page.get_by_label('Protein (g)').fill('25')
 page.get_by_label('Carbohydrates (g)').fill('40')
 page.get_by_label('Fat (g)',exact=True).fill('15')
 page.get_by_role('button',name='Save product').click()
 page.get_by_label('Quantity').fill('150')
 assert '600 kcal' in page.locator('.food-log-preview').inner_text()
 assert '37.5 g' in page.locator('.food-log-preview').inner_text()
 page.get_by_label('Quantity').fill('70')
 assert '280 kcal' in page.locator('.food-log-preview').inner_text()
 assert '17.5 g' in page.locator('.food-log-preview').inner_text()
 page.get_by_role('button',name='100 g').click()
 assert '400 kcal' in page.locator('.food-log-preview').inner_text()
 page.get_by_label('Quantity').fill('150')
 page.get_by_role('button',name='Log food').click()
 assert 'Logged 150 g Homemade oats' in page.locator('#toast').inner_text()
 assert 'Homemade oats' in page.locator('#foodContent').inner_text()
 assert page.locator('.food-meal[data-meal="Breakfast"] .food-meal-toggle').get_attribute('aria-expanded')=='true'
 assert '600' in page.locator('#foodOverview').inner_text()
 page.get_by_role('button',name='Edit',exact=True).click()
 page.get_by_label('Quantity').fill('100')
 page.get_by_role('button',name='Save changes').click()
 assert '400' in page.locator('#foodOverview').inner_text()
 page.get_by_text('More',exact=True).click()
 for action in page.locator('.food-entry-more[open] .food-entry-menu button').all():
  action.scroll_into_view_if_needed()
  assert action.evaluate('el => {const box=el.getBoundingClientRect(), hit=document.elementFromPoint(box.left+box.width/2,box.top+box.height/2);return hit===el||el.contains(hit)}'),action.inner_text()
 page.get_by_role('button',name='Duplicate').click()
 assert page.locator('.food-entry').count()==2
 page.get_by_text('More',exact=True).first.click()
 page.get_by_role('button',name='Move').first.click()
 page.get_by_label('Move to meal').select_option('Lunch')
 page.get_by_role('button',name='Move entry').click()
 # Manual barcode resolves the private product before any API request.
 page.locator('#foodScan').click();page.get_by_label('Barcode',exact=True).fill('0012345678905')
 page.get_by_role('button',name='Look up barcode').click()
 assert 'Homemade oats' in page.locator('.food-log-product').inner_text()
 page.get_by_role('button',name='Cancel').click()
 # Public search and product normalization.
 page.locator('[data-food-tab="discover"]').click()
 page.get_by_label('Find food').fill('Hazelnut')
 page.get_by_role('button',name='Search',exact=True).click()
 page.wait_for_function("document.querySelector('#foodContent').textContent.includes('Hazelnut Spread')",timeout=12000)
 page.locator('.food-product').filter(has_text='Hazelnut Spread').get_by_role('button',name='Log',exact=True).click()
 assert '550' in page.locator('.food-dialog').inner_text()
 page.get_by_role('button',name='Cancel').click()
 # Meal building, goals and statistics.
 page.locator('[data-food-tab="meals"]').click();page.get_by_role('button',name='Create meal').click()
 page.get_by_label('Meal or recipe name').fill('Oat bowl')
 page.get_by_label('Choose an ingredient').select_option(label='Homemade oats')
 page.get_by_role('button',name='Add ingredient').click()
 page.get_by_role('button',name='Save meal').click()
 assert 'Oat bowl' in page.locator('#foodContent').inner_text()
 page.locator('[data-food-tab="goals"]').click();page.locator('#foodContent .food-form-grid input[type=number]').first.fill('2000')
 page.get_by_role('button',name='Save targets').click()
 assert '2,000' in page.locator('#foodOverview').inner_text()
 page.locator('[data-food-tab="stats"]').click();assert 'Tracked days' in page.locator('#foodContent').inner_text()
 page.reload();page.locator('.mobile-nav [data-page="food"]').click()
 assert '2,000' in page.locator('#foodOverview').inner_text()
 page.locator('[data-food-tab="library"]').click();assert 'Homemade oats' in page.locator('#foodContent').inner_text()
 for width,height in [(320,700),(390,844),(430,930),(768,1024),(1440,900)]:
  page.set_viewport_size({'width':width,'height':height})
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'),width
 assert not errors,errors
 print('PASS food UI, product, diary, barcode, search, meal, targets, statistics, persistence and responsive widths')
 browser.close()
server.shutdown()
