import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const CSS = readFileSync(join(import.meta.dirname, '../../../styles/touch.css'), 'utf8');

const [, zone = ''] = CSS.match(/^\.touch \.pad-zone \{([^}]*)\}/m) ?? [];

// The touch pad gives the stick's zone a width and no height, so the stick was drawn and never
// heard a finger until the game's own styles stretched the zone.
describe('the touch stick', () => {
  it('has a zone as tall as the thumb needs', () => {
    expect(zone).toMatch(/\btop:/);
    expect(zone).toMatch(/\bbottom: 0;/);
  });
});
