import { thinkDrummer } from './drummer.js';
import { thinkGongBearer } from './gong-bearer.js';
import { thinkMelee } from './melee.js';
import { thinkSlinger } from './slinger.js';
import { thinkSmokeCarrier } from './smoke-carrier.js';

// [the field of a raider's type, how he fights]
const BRAINS = [
  ['drums', thinkDrummer],
  ['smoker', thinkSmokeCarrier],
  ['gong', thinkGongBearer],
  ['ranged', thinkSlinger],
];

export function brainOf(def) {
  const [, brain] = BRAINS.find(([field]) => def[field]) ?? [];

  return brain ?? thinkMelee;
}
