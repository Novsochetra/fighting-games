import { describe, expect, it } from 'vitest';
import { WEAPONS } from '../../../src/data/weapons/index.js';
import { demosShown } from '../../../src/ui/help/demo-shown.js';
import { heroHtml } from '../../../src/ui/help/help-hero.js';

function show(heroId, { tab, demo = null, device = 'keys' }) {
  const shown = demosShown({ page: 'hero', tab, demo }, heroId);

  return heroHtml({ heroId, tab, device, ...shown });
}

const idsIn = (html) => [...html.matchAll(/data-demo="(\w+)"/g)].map(([, id]) => id);

describe("a hero's page", () => {
  it('lists each move on one tab only', () => {
    const ids = ['moves', 'special'].flatMap((tab) => idsIn(show('bokator', { tab })));

    expect(new Set(ids).size).toBe(ids.length);
    expect(ids).toHaveLength(26);
  });

  it('marks the move that plays, and shows its damage', () => {
    const html = show('bokator', { tab: 'special', demo: 'S1' });

    expect(html).toContain('data-demo="S1" aria-pressed="true"');
    expect(html).toContain('data-demo="S2" aria-pressed="false"');
    expect(html).toContain('Damage <b>11</b>');
  });

  it('lights one key for each press', () => {
    const html = show('bokator', { tab: 'special', demo: 'S2' });

    expect(html.match(/class="demo-key"/g)).toHaveLength(3);
    expect(html.match(/class="demo-run"/g)).toHaveLength(2);
  });

  it('writes the input with the buttons the player has', () => {
    expect(show('bokator', { tab: 'moves' })).toContain('<small>J x5</small>');
    expect(show('bokator', { tab: 'moves', device: 'touch' })).toContain(
      '<small>ATTACK x5</small>',
    );
    expect(show('bokator', { tab: 'special', device: 'pad' })).toContain('<small>Y x2, X</small>');
  });

  it('tells what a plain move does by its notes', () => {
    const html = show('moss', { tab: 'moves', demo: 'C2' });

    expect(html).toContain('Crescent Moon');
    expect(html).toContain('Raises thorns');
  });

  it('closes the special moves with how the hero fights, his own weapon and his ultimate', () => {
    const redstorm = show('redstorm', { tab: 'special' });

    expect(redstorm).toContain('<b>Crimson Chain.</b>');
    expect(redstorm).toContain('<b>Hook.</b> A crimson hook on a long chain.');
    expect(redstorm).not.toContain(WEAPONS.sword.description);
    expect(show('ember', { tab: 'special' })).toContain('<b>Phoenix Pyre.</b> Damage:');
    expect(show('ember', { tab: 'combos' })).not.toContain('demo-notes');
  });
});
