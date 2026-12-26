import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

const page = readFileSync(new URL('../../styles/page.css', import.meta.url), 'utf8');
const rules = page.match(/\nbody \{\n {2}margin[^}]*\}/)[0];

// a thumb held on the stick marked the names of the buttons in blue, and two quick taps on a button
// zoomed the whole page
describe('the browser under a game played with thumbs', () => {
  it('marks no text', () => {
    expect(rules).toContain('-webkit-user-select: none');
  });

  it('scrolls the lists, and zooms nothing', () => {
    expect(rules).toContain('touch-action: pan-x pan-y;');
  });
});
