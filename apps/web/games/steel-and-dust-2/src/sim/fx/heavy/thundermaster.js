import { THUNDERMASTER_HEAVY_ART as ART } from '../../../art/heavy-fx/thundermaster.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyThundermasterCharge', release: 'heavyThundermasterRelease' };

// the staff's arcs are painted in his strips and the spark of each blow is his trail's
// (data/fight-trails/thundermaster.js), so a heavy adds only a few sparks where the staff lands
export const THUNDERMASTER_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release() {},
  trail() {},

  impact(game, hit) {
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3.2 });
  },
};
