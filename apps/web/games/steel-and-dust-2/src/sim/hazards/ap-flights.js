import { circleLight } from '../bosses/ap-false-lights.js';
import { sweepLash } from '../bosses/ap-lash.js';
import { fallStone } from '../bosses/ap-stones.js';
import { flyWisp } from '../bosses/ap-wisps.js';

const MIST_CLEARS = 90;

function stay() {}

// the mist thins out once she is gone
function lie(_game, mist) {
  const isOver = mist.owner.removed || mist.owner.state === 'ko';
  if (isOver) {
    mist.leaves = (mist.leaves ?? 1) - 1 / MIST_CLEARS;
    mist.dead = mist.leaves <= 0;
  }
}

export const AP_FLIGHTS = {
  apLash: (game, lash) => sweepLash(game, lash),
  apWisp: (game, wisp) => flyWisp(game, wisp),
  apBurst: stay,
  apRing: stay,
  apFlare: stay,
  apStone: (game, stone) => fallStone(game, stone),
  apFalseLight: (game, light) => circleLight(game, light),
  apMist: lie,
};
