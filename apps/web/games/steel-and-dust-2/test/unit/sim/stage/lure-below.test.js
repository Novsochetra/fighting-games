import { beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { LURE_BELOW } from '../../../../src/data/lure.js';
import { lightBelow } from '../../../../src/render/scene/lure-light.js';
import { createLuresBelow, updateLuresBelow } from '../../../../src/sim/stage/lure-below.js';
import { createLootGame } from '../../../support/loot-game.js';

const FROM = 400;
const TO = 624;
const RUN = 2.5;

function bayGame() {
  const { game } = createLootGame();
  game.stage.zoneIndex = 0;
  game.luresBelow = createLuresBelow([{ zone: 0, from: FROM, to: TO, y: 154 }]);
  Object.assign(game.player, { x: FROM - LURE_BELOW.edge - 20, y: 120 });

  return { game, bay: game.luresBelow[0] };
}

// he goes on at `pace`; where her light shows on his screen on each tick, and how it moves
function goAlong(game, { ticks, pace }) {
  const [bay] = game.luresBelow;
  const shown = [];
  for (let i = 0; i < ticks; i++) {
    const { x } = bay;
    game.player.x += pace;
    updateLuresBelow(game);
    const light = lightBelow(bay);
    const onScreen = light.x - game.player.x + VIEW_WIDTH * 0.42;
    if (light.alpha > 0 && onScreen > 0 && onScreen < VIEW_WIDTH) {
      shown.push({ lead: light.x - game.player.x, step: bay.x - x });
    }
  }

  return shown;
}

describe('her light far down in a bay', () => {
  let scene;
  beforeEach(() => {
    scene = bayGame();
  });

  it('leads a hero who runs across, before him nearly all the way', () => {
    const shown = goAlong(scene.game, { ticks: 500, pace: RUN });
    const before = shown.filter(({ lead }) => lead > 0);
    const jolts = shown.slice(1).map(({ step }, i) => Math.abs(step - shown[i].step));

    expect(shown.length).toBeGreaterThan(165);
    expect(before.length).toBeGreaterThan(shown.length * 0.7);
    expect(Math.max(...jolts)).toBeLessThan(0.3);
    expect(lightBelow(scene.bay).alpha).toBe(0);
  });

  it('waits no further before him than he can follow, and never for good', () => {
    const { game, bay } = scene;
    game.player.x = FROM;
    goAlong(game, { ticks: 600, pace: 0 });
    expect(bay.x - FROM).toBeGreaterThan(LURE_BELOW.lead - 15);
    expect(bay.x - FROM).toBeLessThanOrEqual(60 + 1);

    goAlong(game, { ticks: 400, pace: 1 });
    expect(lightBelow(bay).alpha).toBe(0);
  });

  it('goes by once, and stays gone', () => {
    const { game } = scene;
    goAlong(game, { ticks: 500, pace: RUN });
    game.player.x = FROM;

    expect(goAlong(game, { ticks: 300, pace: 0 })).toEqual([]);
  });

  it('shows nothing to one who has climbed down to it, and flees one who comes down', () => {
    const { game, bay } = scene;
    Object.assign(game.player, { x: FROM + 50, y: 184 });
    updateLuresBelow(game);
    expect(bay.seen).toBe(false);

    game.player.y = 120;
    goAlong(game, { ticks: 60, pace: 0 });
    game.player.y = 184;
    expect(goAlong(game, { ticks: 160, pace: 0 }).length).toBeLessThan(140);
    expect(lightBelow(bay).alpha).toBe(0);
  });
});
