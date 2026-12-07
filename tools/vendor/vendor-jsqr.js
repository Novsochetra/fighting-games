// Copies the jsQR npm package into packages/qr-scan as an ES module, after `npm install` changes it:
//
//   node tools/vendor/vendor-jsqr.js
import { writeFile } from 'node:fs/promises';
import { VENDORED_JSQR, VENDORED_LICENSE, jsqrModule, readInstalledJsqr } from './jsqr-module.js';

const installed = await readInstalledJsqr();

await writeFile(VENDORED_JSQR, jsqrModule(installed));
await writeFile(VENDORED_LICENSE, installed.license);
console.log(`jsQR ${installed.version} -> ${VENDORED_JSQR}`);
