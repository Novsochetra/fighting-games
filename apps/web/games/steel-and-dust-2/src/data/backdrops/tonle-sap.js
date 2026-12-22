import { TONLE_SAP_SCENES } from './tonle-sap-scenes.js';

// the great lake at night after the monsoon, the floating village on its stilts to one side and
// Phnom Krom's temple on its hill to the other; the storm lights the clouds and the rain blows
// across, far and near, the lamps glint on the water, and the boat chase crosses the open lake from
// bank to bank
export const TONLE_SAP = {
  folder: 'tonle-sap',
  groundTop: 3,
  cliff: true,
  lake: true,
  // the fighters are dark on dark decks at night: a faint glow behind each (fighter-light.js)
  fighterLight: true,
  // the plate is slow enough that its 536 columns last the whole road and never wrap at a seam
  layers: [{ name: 'back', parallax: 0.03 }],
  scenes: TONLE_SAP_SCENES,
  ambient: [
    { kind: 'lightning', plane: 'back', period: 420, top: 0, bottom: 150, strength: 0.08 },
    { kind: 'glints', plane: 'back', count: 12, top: 124, bottom: 150, drift: 0.06 },
    { kind: 'mist', plane: 'back', y: 160, height: 20, drift: 0.3 },
    { kind: 'rain', plane: 'back', count: 60, speed: 2.4, length: 6, drift: 0.2 },
    { kind: 'glints', plane: 'front', count: 10, top: 200, bottom: 212, drift: 1 },
    { kind: 'rain', plane: 'front', count: 32, speed: 4, length: 9, drift: 1.1 },
    // the same period strikes on the same tick, so the flash lights the houses, decks and
    // fighters along with the clouds
    { kind: 'lightning', plane: 'front', period: 420, top: 0, bottom: 216, strength: 0.05 },
  ],
};
