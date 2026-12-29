import { DROP } from '../../data/ambush.js';
import { HANGER } from '../../data/roof-hanger.js';
import { heroNear } from '../coop/heroes.js';
import { roofTell } from '../fx/roof-tell.js';
import { roofedSpot } from '../stage/roofs.js';

const NEARBY = [0, -32, 32, -64, 64, -96, 96];

// he waits under the roof nearest the spot the wave gave him
function hang(game, mark) {
  const spot = roofedSpot(game, { around: mark.x, offsets: NEARBY });
  mark.roofY = spot?.roof ?? null;
  if (spot) {
    mark.x = spot.x;
    mark.y = spot.floor;
  }
}

// how a raider waits under the roof and how he lets go (`drops: 'roof'`); under the open sky he
// falls from above the screen with no rope
export const ROOF = {
  wait(game, mark) {
    hang(game, mark);
    if (mark.roofY !== null && mark.time === DROP.warn - HANGER.tellBeforeDrop) {
      const direction = mark.x < heroNear(game, mark.x).x ? -1 : 1;

      roofTell(game, { x: mark.x, y: mark.roofY, direction });
    }
  },

  leave(game, mark) {
    const { raider } = mark;
    if (mark.roofY !== null) {
      raider.y = mark.roofY + HANGER.hangsBelow;
      raider.ropeTop = mark.roofY;
      raider.letGoAt = raider.animTime;
    }

    game.io.sfx('perchLeap', false, { x: mark.x });
  },
};
