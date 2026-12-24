import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const STYLES = join(import.meta.dirname, '../../styles');
const ALLOWED = ["'Launch Plate'", 'var(--font-plate)', 'inherit'];
const sheets = readdirSync(STYLES).map((file) => readFileSync(join(STYLES, file), 'utf8'));
const allOf = (pattern) => sheets.flatMap((sheet) => [...sheet.matchAll(pattern)]);

describe('the font of the game', () => {
  it('is one for every text', () => {
    const faces = allOf(/@font-face \{[^}]*font-family: ([^;]+);/g).map(([, name]) => name);
    const used = allOf(/^\s+font-family: ([^;]+);/gm).map(([, name]) => name);
    const tokens = allOf(/--font-plate: ([^;,]+)/g).map(([, name]) => name);

    expect(new Set(faces)).toEqual(new Set(["'Launch Plate'"]));
    expect(tokens).toEqual(["'Launch Plate'"]);
    expect(used.filter((name) => !ALLOWED.includes(name))).toEqual([]);
  });

  it('ships each of its weights', () => {
    const files = allOf(/url\('?([^')]+\.woff2)'?\)/g).map(([, file]) => join(STYLES, file));

    expect(files.length).toBe(2);
    expect(files.every((file) => existsSync(file))).toBe(true);
  });
});
