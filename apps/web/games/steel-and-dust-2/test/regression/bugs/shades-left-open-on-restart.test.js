// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { startMission } from '../../../dev/tour/src/start-mission.js';
import { openPage } from '../../support/menu-page.js';

// Bug: the map tour's Start mission, pressed while a mission was under way, left the Shades open
// over the new run. The menus lay themselves out again only when the game's mode changes, and a run
// begun from play stays in play; a run begun from the Shades now has the menus laid out afresh
describe('a run begun from the Shades while another is under way', () => {
  it('closes the Shades and plays, as the map tour starts one mission from another', () => {
    const { game, act, menus } = openPage();
    startMission({ game, act }, 4, 'moss');
    menus.sync();
    expect(game).toMatchObject({ mode: 'play', missionIndex: 4, partner: null });
    startMission({ game, act }, 2, 'moss');
    menus.sync();

    expect(game).toMatchObject({ mode: 'play', missionIndex: 2 });
    expect(menus.state.stack).toEqual([]);
  });
});
