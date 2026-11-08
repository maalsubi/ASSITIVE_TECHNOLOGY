# Production deployment preparation

Prepared for a single Render Node web service. No public deployment has been performed. The frontend and API use the same origin; `/api/contact` stays relative. No browser API keys are needed.

## After the owner approves public deployment

1. Push the reviewed checkout to the owner's private Git repository. Do not include `.env`, backups, inquiry data or Blender render intermediates. Review large CAD files before pushing; the runtime assets are in `client/public/assets`.
2. In Render, choose **New → Web Service**, connect that repository, select the reviewed branch, and choose **Node**. Leave Root Directory empty.
3. Build command: `npm ci --include=dev && npm run check && npm run build`. Start command: `npm start`. Health check path: `/api/health`. Use Node 24 (`NODE_VERSION=24`). Disable automatic deploys until release approval.
4. Set `NODE_ENV=production`, `HOST=0.0.0.0` and `TRUST_PROXY_HOPS=1` only after confirming Render is the single trusted proxy in front of the service. Let Render supply `PORT`.
5. For existing file persistence, select a plan supporting persistent disks. Mount a disk at `/var/data` and set `INQUIRY_DATA_DIR=/var/data/tsi-inquiries`. Do not use ephemeral disk for inquiries. Alternatively configure the existing `MONGODB_URI` integration with a durable database; test connectivity before release.
6. Optional notification secrets: `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `MAIL_FROM`, `CONTACT_TO`. Enter these in Render's environment settings, never in frontend variables or Git. No SMTP or MongoDB credentials were supplied for live verification.
7. After the deployment URL or custom domain is chosen, change `og:image` in `client/index.html` to the absolute HTTPS URL of `/assets/tsi-module-hero.png`; add `og:url` and canonical URL using that real domain. No domain was provided, so these must be finalized before public sharing.
8. Review disk backups and inquiry retention. Then, only with explicit approval, create/deploy the service, attach the domain and verify HTTPS, `/api/health`, every navigation anchor, both CAD viewers, images/favicon and a real contact inquiry. Check persistence after a service restart and deployment.

Official platform references checked 6 November 2026: https://render.com/docs/deploy-node-express-app , https://render.com/docs/web-services , https://render.com/docs/disks . Render requires listening on `0.0.0.0`; its default filesystem is ephemeral and persistent disks require an eligible paid service.

## Local production check

From the repository root run `npm run check`, `npm test`, `npm run build`, then `npm start`. The Express build serves `client/dist` and the API together. To isolate QA inquiries, use `PORT=3100 INQUIRY_DATA_DIR=/private/tmp/tsi-production-qa npm start`. Keep local HOST on loopback. Test notifications with separate test credentials if needed.

## Release limitations

The cinematic film is not complete and its temporary video and poster are excluded from the public assets. How It Works uses deliberate text explanations of the two feedback directions. No specification table is shown because documented values have not been supplied. Final domain metadata, hosting plan, persistent storage and optional notification credentials require owner configuration. Hardware performance claims remain outside this website validation.
