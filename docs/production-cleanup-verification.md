# Production cleanup validation — 6 November 2026

No public deployment was performed. The compiled frontend and API were served together by Express on loopback port 3100, with test-only inquiry storage in `/private/tmp/tsi-production-qa` and SMTP disabled.

- TypeScript checks, production build and both existing API suites pass. API regression coverage includes malformed inputs, honeypot, successful persistence, spam rate limiting and storage failure responses.
- Browser contact checks: empty fields rejected, invalid email rejected, valid test inquiry returned a success reference; the corresponding record exists in isolated storage. Loading and error branches remain in the original form; server failures are covered by the regression suite rather than induced against the browser session.
- All five navigation anchors work. All displayed images load. Both actual CAD viewers rendered, including the module's separated boards. No production browser errors or warnings were captured. No video element is rendered.
- Page text contains no STEP filenames, source-solid/web-group counts, pending-specification table or production-preview status. The unfinished video and poster were moved out of public assets.
- No horizontal overflow at 320, 375, 390 or 430 pixels. CAD controls remain within each mobile viewer; contact form visually inspected at 390px. Desktop module exploration was visually inspected. Existing scroll timeline calculations and geometry were left intact.
- Reduced-motion code paths were reviewed; browser media emulation was unavailable. Full touch-device testing and live SMTP/MongoDB verification were not performed.
- Title, description, light theme color, favicon and Open Graph fields are present. The final domain is unknown: absolute sharing-image, canonical and og:url values remain a release configuration step.
- Existing build warnings: large lazy-loaded Three.js chunk and two upstream Zod annotation notices. CAD assets remain lazy-loaded and rendering is paused outside visibility. No geometry optimization was applied that could alter the CAD.
- A legacy, unused EngineeringScene source references the retired human asset. That component is outside the current production route/bundle; no such request is made by the production page.

See `deployment.md` for exact Render service, build/start, persistent storage, environment and release steps. The production screenshot is `production-cleanup-preview.jpg`.
