import { BLUETIGER_HEAVY_ART as ART } from '../../../art/heavy-fx/bluetiger.js';
import { defaultKit, fxSparks } from './default-kit.js';

const SOUNDS = { charge: 'heavyBluetigerCharge', release: 'heavyBluetigerRelease' };

// the arcs of his nunchaku are painted in his strips and the burst of each blow is his trail's
// (data/fight-trails/bluetiger.js), so a heavy adds only a few sparks where it lands
export const BLUETIGER_HEAVY_KIT = {
  ...defaultKit(ART, SOUNDS),
  release() {},
  trail() {},

  impact(game, hit) {
    fxSparks(game, { x: hit.x, y: hit.y, count: 4, color: ART.hot, speed: 3.2 });
  },
};
