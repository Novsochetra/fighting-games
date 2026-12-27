import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { run } from './shoot-chrome.mjs';
import { flag } from './shoot-options.mjs';

const out = flag('out', 'shots');
mkdirSync(out, { recursive: true });

export const picture = () => run(`return window.__shoot.canvas.toDataURL('image/png');`);

export function save(name, dataUrl) {
  writeFileSync(join(out, `${name}.png`), Buffer.from(dataUrl.split(',')[1], 'base64'));
}
