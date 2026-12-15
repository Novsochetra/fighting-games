// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { openPage } from '../../support/menu-page.js';

// Bug: the map tour's Start mission, pressed while a mission was under way, left the Shades open
// over the new run. The menus lay themselves out again only when the game's mode changes, and a run
// begun from play stays in play; a run begun from the Shades now has the menus laid out afresh
const SAVED = { mission: 4, score: 0, coins: 0, playTime: 1, continues: 0, lives: 3, ultMeter: 0 };

describe('a run begun from the Shades while another is under way', () => {
  it('closes the Shades and plays, as the map tour starts one mission from another', () => {
    const page = openPage({ checkpoint: SAVED });
    page.act('continueSaved');
    page.act('hero-moss');
    page.menus.sync();

    page.game.checkpoint = { ...SAVED, mission: 2 };
    page.act('continueSaved');
    page.act('hero-moss');
    page.menus.sync();

    expect(page.game).toMatchObject({ mode: 'play', missionIndex: 2 });
    expect(page.menus.state.stack).toEqual([]);
  });
});
