import { readFile } from 'node:fs/promises';
import { describe, expect, it } from 'vitest';
import {
  VENDORED_JSQR,
  VENDORED_LICENSE,
  jsqrModule,
  readInstalledJsqr,
} from '../../jsqr-module.js';

describe('the copy of jsQR the games load', () => {
  it('is the installed package, as tools/vendor/vendor-jsqr.js writes it', async () => {
    const installed = await readInstalledJsqr();

    expect(await readFile(VENDORED_JSQR, 'utf8')).toBe(jsqrModule(installed));
    expect(await readFile(VENDORED_LICENSE, 'utf8')).toBe(installed.license);
  });

  it('is an ES module that hands over jsQR', async () => {
    const { default: jsQR } = await import(VENDORED_JSQR);

    expect(typeof jsQR).toBe('function');
  });
});
