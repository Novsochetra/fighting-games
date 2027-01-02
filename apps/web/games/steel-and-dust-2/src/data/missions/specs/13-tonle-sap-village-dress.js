import { designOf } from './13-tonle-sap-design.js';

const { at } = designOf(68);

const placed = (pieces) => pieces.map(([x, ...rest]) => [at(x), ...rest]);

const FIRST_BANK = [
  [-122, 'ts-reeds'],
  [16, 'ts-reeds'],
  [63.5, 'ts-jar-small'],
  [88, 'ts-hen'],
  [113.5, 'ts-lantern'],
  [98, 'ts-reeds-low', -68],
];

const ISLET = [
  [1064, 'ts-egret'],
  [978, 'ts-reeds-low', -30],
  [1102, 'ts-reeds-low-turned', -37],
];

const FAR_BANK = [
  [1575, 'ts-jar'],
  [1618, 'ts-reeds'],
  [1556, 'ts-reeds-low', -61],
];

// past the last house the bank goes on, bare and calm, to where the market's first raft lies
const LAST_BANK = [
  [1706, 'ts-rack'],
  [1752, 'ts-basket'],
];

export const VILLAGE_DRESS = placed([...FIRST_BANK, ...ISLET, ...FAR_BANK, ...LAST_BANK]);
