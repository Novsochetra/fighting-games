import { TAU } from '../../../lib/scalar.js';
import { BANK_LONG } from '../../../models/props/temple-bank.js';
import { SITES } from './plan.js';
import { BASINS } from './sites.js';

const SIDES = [
  { axis: 1, sign: 1, turn: 0 },
  { axis: 1, sign: -1, turn: TAU / 2 },
  { axis: 0, sign: 1, turn: TAU / 4 },
  { axis: 0, sign: -1, turn: -TAU / 4 },
];

// `facing` is 1 for an island's shore, -1 for a basin's.
function banksRound({ x, z, y }, half, facing) {
  return SIDES.flatMap(({ axis, sign, turn }) => {
    const long = half[1 - axis] * 2;
    const count = Math.ceil(long / BANK_LONG);
    const step = count > 1 ? (long - BANK_LONG) / (count - 1) : 0;

    return Array.from({ length: count }, (_, i) => {
      const along = i * step - (long - BANK_LONG) / 2;
      const away = sign * half[axis];
      const [left, far] = axis ? [along, away] : [away, along];

      return {
        model: 'bank',
        x: x + left,
        z: z + far,
        y,
        turn: facing > 0 ? turn : turn + TAU / 2,
      };
    });
  });
}

const isMoated = ({ inner, outer, kind }) => outer[0] > inner[0] && kind !== 'ruin';

export const banks = () =>
  SITES.filter(isMoated).flatMap((site) => {
    const { x, z, ground, inner, outer, kind } = site;
    const home = { x, z, y: ground };
    const farBank = outer.map((half) => half + 6);

    return [
      ...banksRound(home, inner, 1),
      ...(kind === 'lake' ? [] : banksRound(home, farBank, -1)),
      ...BASINS[kind].flatMap(([left, far, halfX, halfZ]) =>
        banksRound({ x: x + left, z: z + far, y: ground }, [halfX, halfZ], -1),
      ),
    ];
  });
