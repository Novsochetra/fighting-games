import { NIGHTVIPER_HEAVY_ART as ART } from '../../../art/heavy-fx/nightviper.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyNightviperCharge', release: 'heavyNightviperRelease' };

// the arcs of her swords are painted in her strips and the burst of each blow is her trail's
// (data/fight-trails/nightviper.js), so a heavy adds only a few sparks where it lands
export const NIGHTVIPER_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release() {},
  trail() {},

  impact(game, hit) {
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3.2 });
  },
};
