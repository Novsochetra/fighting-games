import { drawBeamMotes } from './beam-motes.js';
import { drawBlownLeaves } from './blown-leaves.js';
import { drawGustBank } from './gust-bank.js';
import { drawSandGust } from './sand-gust.js';
import { drawWindWisps } from './wind-wisps.js';

// what the wind drives over a dry road and through its ruins: dust, sand, leaves
export const DRY_AIR = {
  blownLeaves: { draw: drawBlownLeaves, color: 'leaves' },
  gustBank: { draw: drawGustBank, color: null },
  sandGust: { draw: drawSandGust, color: 'windWisps' },
  windWisps: { draw: drawWindWisps, color: 'windWisps' },
  beamMotes: { draw: drawBeamMotes, color: 'beamMote' },
};
