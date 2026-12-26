import { REDSTORM_HEAVY_ART as ART } from '../../../art/heavy-fx/redstorm.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyRedstormCharge', release: 'heavyRedstormRelease' };

// the hook's arcs are painted in his strips and the burst of each blow is his trail's
// (data/fight-trails/redstorm.js), so a heavy adds only a few sparks where the hook bites
export const REDSTORM_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release() {},
  trail() {},

  impact(game, hit) {
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3.2 });
  },
};
