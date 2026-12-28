import { describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { hasDemos } from '../../../src/data/move-demos/index.js';
import { combosHtml } from '../../../src/ui/help/combos.js';
import { controlDemosHtml } from '../../../src/ui/help/controls.js';
import { movesHtml } from '../../../src/ui/help/moves.js';

const cap = (key) => `<kbd class="k">${key}</kbd>`;
const show = (demoId, touch = false) => combosHtml({ heroId: 'bokator', demoId, touch });

describe('the Combos page of How to play', () => {
  it('lists the moves by kind and marks the one that plays', () => {
    const html = show('S2');

    expect(html.indexOf('Combos')).toBeLessThan(html.indexOf('Special moves'));
    expect(html.indexOf('Special moves')).toBeLessThan(html.indexOf('Ultimate'));
    expect(html).toContain('data-demo="S2" aria-selected="true">Naga Knee<');
    expect(html).toContain('data-demo="S1" aria-selected="false"');
    expect(html).toContain('data-demo-hero="bokator" aria-selected="true"');
  });

  it('writes one key for each press', () => {
    const keys = [cap('K'), cap('K'), cap('J')].map((key) => `<li class="demo-key">${key}</li>`);

    expect(show('S2')).toContain(`<ol class="demo-keys">${keys.join('')}</ol>`);
    expect(show('dash')).toContain(cap('Shift'));
    expect(show('AS')).toContain(cap('Space'));
  });

  it('names the buttons on a touch screen', () => {
    expect(show('dash', true)).toContain(cap('DASH'));
    expect(show('AS', true)).toContain(cap('JUMP'));
    expect(show('S1', true)).toContain(cap('HEAVY'));
    expect(show('S1', true)).not.toContain(cap('K'));
  });
});

describe('the played moves of the Moves page', () => {
  const own = HEROES.find(({ id }) => !hasDemos(id));
  const moves = (demoId) =>
    movesHtml({ heroId: 'bokator', ownHeroId: own.id, demoId, touch: false });

  it('lists each move with its damage, and tells more of the one picked', () => {
    const html = moves('S1');

    expect(html).toContain('data-demo="S1" aria-selected="true">Elbow Crush<span');
    expect(html).toContain('Damage <b>11</b>');
    expect(html).toContain('Armor');
    expect(html).not.toContain('<table');
  });

  it('writes the input in words only where the lit keys do not say it', () => {
    expect(moves('S1')).toContain('</b> Damage');
    expect(moves('C2')).toContain(`</b> hold ${cap('K')} to max<br>Damage`);
  });

  it("shows the hero's own weapon and no other to choose", () => {
    expect(moves('L1')).toContain('<b>Fists.</b>');
    expect(moves('L1')).not.toMatch(/>(Sword|Spear|Axe)</);
  });

  it("offers the player's own hero beside the ones played out", () => {
    expect(moves('L1')).toContain(`data-demo-hero="${own.id}" aria-selected="false">${own.name}<`);
    expect(moves('L1')).toContain('data-demo-hero="bokator" aria-selected="true"');
  });
});

describe('the played buttons of the Controls page', () => {
  it('writes the arrows and buttons as keys', () => {
    const jump = (touch) => controlDemosHtml({ heroId: 'bokator', demoId: 'jump', touch });

    expect(jump(false)).toContain(`${cap('→')} + ${cap('Space')}`);
    expect(jump(true)).toContain(`${cap('→')} + ${cap('JUMP')}`);
  });
});
