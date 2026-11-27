# Optional AI label recognition

ASCEND currently recognizes nutrition labels locally with Tesseract.js in English and German. This needs no account, API key, proxy, or photo upload. Manual review and correction are required before saving.

An external AI fallback is intentionally **not enabled**. To add one later, deploy a separate authenticated server-side endpoint (for example, a Cloudflare Worker) and store the provider credential only in its encrypted server secret store. Restrict access to the ASCEND owner with server-verified authentication, enforce an image size and request limit, and permit the ASCEND site origin in CORS. The browser must ask for explicit consent before sending each image. Validate the response using the same nonnegative, per-100 g/ml and plausibility rules as local OCR; display the original image, uncertain fields, and editable values before saving. Never put a provider key in this public repository or in browser storage.

No external AI provider, credential, or deployment is required for the working Food feature. There is no AI endpoint to configure in this version.
