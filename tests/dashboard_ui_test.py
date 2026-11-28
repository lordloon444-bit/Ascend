"""Smoke test for the compact dashboard layouts and navigation."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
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
    page.locator('.mobile-nav [data-page="journal"]').click()
    assert page.locator('#journalForm').is_hidden()
    page.locator('#journalComposeToggle').click()
    assert page.locator('#journalForm').is_visible()
    page.locator('#journalTitle').fill('A good day')
    page.locator('#journalText').fill('A short reflection')
    page.locator('#journalForm button[type="submit"]').click()
    assert page.locator('#journalForm').is_hidden()
    assert page.get_by_text('A good day').is_visible()
    page.reload()
    assert page.locator('#page-journal.active').count() == 1
    page.locator('.mobile-nav [data-page="fitness"]').click()
    assert page.locator('#workoutPlanManager').get_attribute('open') is None
    assert page.locator('#exerciseList .exercise').count() >= 1
    page.locator('#workoutPlanManager summary').click()
    assert page.locator('#workoutDayName').is_visible()
    page.locator('#addWorkoutDay').click()
    assert page.locator('#workoutDayName').evaluate('(element) => element === document.activeElement')
    page.locator('#workoutDayName').fill('Legs')
    page.locator('#workoutDayName').press('Tab')
    assert page.get_by_role('button', name='Legs').count() == 1
    page.go_back()
    assert page.locator('#page-journal.active').count() == 1
    nav = page.locator('.mobile-nav').bounding_box()
    assert nav['x'] == 0 and round(nav['width']) == 390
    page.locator('.mobile-nav [data-page="goals"]').click()
    page.locator('#newGoal').fill('Read more')
    page.locator('#goalForm button[type="submit"]').click()
    page.get_by_role('button', name='Edit goal').click()
    page.get_by_label('Goal name').fill('Read daily')
    page.get_by_role('button', name='Save', exact=True).click()
    assert page.get_by_text('Read daily').is_visible()
    page.locator('.mobile-nav [data-page="affirmations"]').click()
    assert page.locator('#affirmation').is_visible()
    page.locator('.mobile-nav [data-page="food"]').click()
    assert page.locator('#foodRoot').inner_text().strip()
    assert not errors, errors
    browser.close()
server.shutdown()
print('PASS dashboard navigation, journal, workout management, and phone navigation')
