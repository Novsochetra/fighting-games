import { drawBatRibbon } from './bat-ribbon.js';
import { drawGongRibbon } from './gong-ribbon.js';
import { drawPbTollBar } from './pb-toll-bar.js';

export const BANAN_AIR = {
  batRibbon: { draw: drawBatRibbon, color: null },
  gongRibbon: { draw: drawGongRibbon, color: null },
  pbTollBar: { draw: drawPbTollBar, color: null },
};
