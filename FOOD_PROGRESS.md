# Food integration progress

## Checkpoint

The pre-integration code is recoverable at local Git tag `checkpoint/pre-food-fda52f0` (commit `fda52f0`). The working tree was clean before work began. Work stays on `main` as previously requested by the owner.

## Architecture and decisions

ASCEND is a static GitHub Pages site. `index.html` contains all existing page shells, CSS, and JavaScript. Browser data uses prefixed localStorage keys; journal attachments use IndexedDB. Cloud backup serializes a version 1 envelope with `ASCEND-v3` payload into the private `ASCEND-Data` repository through the browser. Existing data formats and the original five pages must remain readable. Food data will be an optional `food` field in that payload, with safe defaults for older backups. Food photographs will be compressed or ephemeral, never sent to Open Food Facts.

Open Food Facts search uses the CORS-enabled Search-a-licious `/search` API. Search results contain product previews; choosing one fetches its full nutrition data from the CORS-enabled product API. Requests are throttled and cached. Browser JavaScript cannot set a custom User-Agent header. No private product is uploaded to Open Food Facts.

## Completed

- Inspected existing pages, navigation, storage, backups, and conflict handling.
- Checked official Open Food Facts, ZXing, and Tesseract.js documentation.
- Built the Food diary, product library, public search, barcode lookup, camera and image scanner, label OCR, recipe builder, nutrition targets, statistics and responsive UI.
- Integrated Food with local backup, import, cloud payloads, digest comparisons, conflict resolution, and safe defaults for older backups.
- Added pure calculation tests, browser UI tests, real English and German OCR fixtures, a live browser API check, and existing dashboard regression checks.
- Verified the real public search and product-detail endpoints from a browser, inspected the Food page at phone width, and reran the existing GitHub sync regression test successfully (one simulated drag attempt was flaky, passing on rerun).
- Final local checks passed: calculation and parser tests, Food browser workflow at five viewport widths, real English/German OCR, simulated camera denial and stream cleanup, live API browser access, existing GitHub sync regression, JavaScript syntax, and Git whitespace validation.
- Published on `main` in commit `78d4f0a`. GitHub Pages deployment succeeded, and the live site passed Food navigation plus real product-name search with 20 results.
- Food UX specialist reviewed the live phone layout and logging flow. Follow-up pass added a prominent live quantity preview, quick amounts, clearer completion feedback, compact non-diary summary, simpler diary actions, in-app move/copy controls, searchable recipe ingredients, and a shorter product form.
- Added 27 everyday reference foods from USDA FoodData Central SR Legacy, with category browsing and common German search terms. Search shows these foods before public packaged products. Listings show available calories per 100 g and per reference piece; products with no calorie data now offer manual nutrition entry before logging.
- Food target cards now show yellow progress, green within 15% of target, and red above target; protein stays green above target. Focused browser tests cover the onion quantity preview, target thresholds, and missing nutrition path.

## Remaining

- Camera hardware and varied real-world nutrition labels require testing on a phone; the camera and OCR paths have manual entry fallbacks.
- User reports their reflective, text-heavy black-and-white nutrition label is not recognized reliably. A focused capture and OCR improvement pass remains for later; no claim is made that this specific label works.
- Optional AI recognition needs a separately deployed, access-controlled proxy and credentials. It is not configured; local Tesseract OCR is the primary working path.
