import { afterEach, describe, expect, it } from 'vitest';

import { shoreToStrike, toppleComing } from '../../../../../dev/tour/src/autopilot/shores.js';
import { knockAllShores, knockShore } from '../../../../../src/sim/hazards/topples.js';
import { TOWER, toppleGame } from '../../../../support/topple-game.js';

let road = null;
afterEach(() => road.restore());

function standingAt(offset, zone) {
  road = toppleGame(zone);
  road.game.player.x = road.at(offset);

  return road;
}

describe('the shore the autopilot goes for', () => {
  it('is the nearest one still up of a bridge ahead, though it stands behind him', () => {
    const { game, topple } = standingAt(520);

    expect(shoreToStrike(game)).toBe(topple.shores[1]);

    knockShore(game, topple, topple.shores[1]);

    expect(shoreToStrike(game)).toBe(topple.shores[0]);
    expect(shoreToStrike(game, new Set([topple.shores[0]]))).toBeNull();
  });

  it('is none past the bridge, out of a screen, or of a thing that leaves no bridge', () => {
    expect(shoreToStrike(standingAt(TOWER.at + TOWER.length + 20).game)).toBeNull();
    road.restore();
    expect(shoreToStrike(standingAt(20).game)).toBeNull();
    road.restore();

    const pier = { ...TOWER, deck: undefined };

    expect(shoreToStrike(standingAt(400, { topples: [pier] }).game)).toBeNull();
  });
});

describe('the bridge it waits for', () => {
  it('is the one coming down right now', () => {
    const { game, topple } = standingAt(400);

    expect(toppleComing(game)).toBeNull();

    knockAllShores(game, topple);

    expect(toppleComing(game)).toBe(topple);
  });
});
