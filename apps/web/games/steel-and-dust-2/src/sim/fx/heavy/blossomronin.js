import { BLOSSOMRONIN_HEAVY_ART as ART } from '../../../art/heavy-fx/blossomronin.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyBlossomroninCharge', release: 'heavyBlossomroninRelease' };

// the arcs of his sword are painted in his strips and the cut each blow leaves is his trail's
// (data/fight-trails/blossomronin.js), so a heavy adds only a few sparks where it lands
export const BLOSSOMRONIN_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release() {},
  trail() {},

  impact(game, hit) {
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3.2 });
  },
};
