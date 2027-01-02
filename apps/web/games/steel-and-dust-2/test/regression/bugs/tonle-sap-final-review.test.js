import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME = join(import.meta.dirname, '../../..');
const lakeSprite = (file) => readPngAlpha(join(GAME, 'assets/sprites/lake', file));

describe('the Tonle Sap stage, as the last Fable review found it', () => {
  it('leaves no keying crumbs on the blast', () => {
    expect(lakeSprite('blast.png').alpha(303, 32)).toBe(0);
  });
});
