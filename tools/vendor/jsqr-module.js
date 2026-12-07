import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const JSQR = path.join(REPO, 'node_modules/jsqr');

export const VENDORED_JSQR = path.join(REPO, 'apps/web/packages/qr-scan/src/vendor/jsqr.js');
export const VENDORED_LICENSE = path.join(REPO, 'apps/web/packages/qr-scan/src/vendor/LICENSE');

// jsQR ships only a UMD bundle, which a browser cannot import, and the games load their modules as
// written in dev; given a CommonJS module and exports of its own, the bundle takes its first branch
// and the copy is a plain ES module the browser, Vite and the tests all import alike
export function jsqrModule({ source, version }) {
  const header = [
    '// written by tools/vendor/vendor-jsqr.js from node_modules/jsqr: run it, never edit this',
    `/*! jsQR ${version} | https://github.com/cozmo/jsQR | Apache License 2.0 */`,
    'const module = { exports: {} };',
    'const exports = module.exports;',
  ];

  return `${header.join('\n')}\n${source}\nexport default module.exports;\n`;
}

export async function readInstalledJsqr() {
  const [source, manifest, license] = await Promise.all([
    readFile(path.join(JSQR, 'dist/jsQR.js'), 'utf8'),
    readFile(path.join(JSQR, 'package.json'), 'utf8'),
    readFile(path.join(JSQR, 'LICENSE'), 'utf8'),
  ]);

  return { source, version: JSON.parse(manifest).version, license };
}
