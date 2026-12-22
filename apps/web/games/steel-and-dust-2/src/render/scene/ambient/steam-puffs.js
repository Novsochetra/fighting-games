import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

const PUFFS = 4;
const FOG = { blend: 'source-over' };

function puffBox(spot, { share, effect, cameraX }) {
  const [from, to] = effect.size ?? [10, 36];
  const size = from + (to - from) * share;

  return {
    ...FOG,
    x: spot.x - cameraX - size / 2 + share * (effect.lean ?? 0),
    y: spot.y - share * (effect.rise ?? 40) - size * 0.8,
    width: Math.round(size),
    height: Math.round(size * 0.9),
    alpha: (effect.alpha ?? 0.55) * (1 - share),
  };
}

export function drawSteamPuffs(painter, { effect, tick, cameraX, sprites }) {
  const life = effect.life ?? 90;
  effect.emitters.forEach((spot, index) => {
    if (Math.abs(spot.x - cameraX - VIEW_WIDTH / 2) > VIEW_WIDTH) {
      return;
    }

    for (let puff = 0; puff < PUFFS; puff++) {
      const age = (tick + index * 53 + (puff * life) / PUFFS) % life;
      const share = age / life;
      const name = share < 0.6 ? 'tide-part-0' : 'tide-part-3';
      drawFx(painter, sprites, name, puffBox(spot, { share, effect, cameraX }));
    }
  });
}
