import { playing, still } from './phnom-banan-dress-make.js';

// the bridge's own pieces, drawn and cut by concepts/stages/phnom-banan/scripts/pb_zone_bridge_*.py
export const PHNOM_BANAN_BRIDGE_MADE = {
  ...still('br-gate', { behind: true, sink: 1 }),
  ...still('br-house', { behind: true, sink: 3 }),
  ...still('br-stall', { behind: true, sink: 1 }),
  // from the highest tread's walk line to the screen's foot
  ...still('br-treads-up br-treads-down', { behind: true, sink: 64 }),
  ...still('br-barge', { behind: true }),
  ...still('br-matboat br-prop br-cargo br-islet pier-stump-tall'),
  ...still('br-jars br-dugout', { sink: 1 }),
  ...playing('br-lantern', 4, 20),
};
