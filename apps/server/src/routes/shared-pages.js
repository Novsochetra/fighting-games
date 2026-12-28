import { sendBody, sendNotFound } from '../http-responses.js';
import { splitRequestTarget } from '../static-path.js';

const SHARED_PATH = /^\/shared\/([a-f0-9]{32})\/?$/;
const PATIENCE_MS = 10_000;
// The secret in the address is all that hides the page, so no search engine lists it, no cache keeps
// it and no site its links lead to learns it.
const HIDDEN_HEADERS = {
  'Cache-Control': 'private, no-store',
  'Referrer-Policy': 'no-referrer',
  'X-Robots-Tag': 'noindex, nofollow',
};

export function sharedPageKey(pathname) {
  const secret = SHARED_PATH.exec(pathname)?.[1];

  return secret ? `shared/${secret}/index.html` : null;
}

async function sendSharedPage(response, url) {
  const page = await fetch(url, { signal: AbortSignal.timeout(PATIENCE_MS) });

  // CloudFront may not list the bucket, so S3 answers 403 for a file that is not there
  if (page.status === 403 || page.status === 404) {
    return sendNotFound(response);
  }

  if (!page.ok) {
    throw new Error(`The file store answered ${page.status} for a shared page`);
  }

  return sendBody(response, {
    status: 200,
    contentType: 'text/html; charset=utf-8',
    body: await page.text(),
    headers: HIDDEN_HEADERS,
  });
}

// These pages stand before the static files, not among the API's routes: a link to one is opened from
// a chat or a mail, and the API refuses what comes from another site.
export function withSharedPages({ storage, serveStatic }) {
  return function serve(request, response) {
    const key = sharedPageKey(splitRequestTarget(request.url).pathname);

    return key && storage
      ? sendSharedPage(response, storage.urlOf(key))
      : serveStatic(request, response);
  };
}
