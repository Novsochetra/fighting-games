import { ANGKOR_HEAVY_ART as ART } from '../../../art/heavy-fx/angkor.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyAngkorCharge', release: 'heavyAngkorRelease' };

// the arcs of his dav are painted in his strips and the burst of each blow is his trail's
// (data/fight-trails/angkor.js), so a heavy adds only a few sparks where it lands
export const ANGKOR_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release() {},
  trail() {},

  impact(game, hit) {
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3 });
  },
};
