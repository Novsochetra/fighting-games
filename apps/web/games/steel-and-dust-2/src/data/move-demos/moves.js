import { TECHNIQUE_ORDER } from '../move-list.js';
import { heroMoves } from '../styles/index.js';
import { ultimateDemo } from './ultimate.js';

// the presses that bring each move out; a blow in the air is shown on a raider thrown up for it
const MOVE_STEPS = {
  L1: ['L1'],
  L2: ['L1', 'L2'],
  L3: ['L1', 'L2', 'L3'],
  L4: ['L1', 'L2', 'L3', 'L4'],
  L5: ['L1', 'L2', 'L3', 'L4', 'L5'],
  LLK: ['L1', 'L2', 'LLK'],
  K1: ['K1'],
  K2: ['K1', 'K2'],
  K3: ['K1', 'K2', 'K3'],
  C1: ['C1'],
  C2: ['C2'],
  UK: ['UK'],
  UL: ['UL'],
  DL: ['DL'],
  DA: ['dash', 'DA'],
  AL: ['UK', 'follow', 'AL'],
  AL2: ['UK', 'follow', 'AL', 'AL2'],
  AL3: ['UK', 'follow', 'AL', 'AL2', 'AL3'],
  AK: ['UK', 'follow', 'AK'],
  ADK: ['jump', 'ADK'],
  ADL: ['jump', 'ADL'],
  S1: ['K1', 'S1'],
  S2: ['K1', 'K2', 'S2'],
  S3: ['K1', 'K2', 'K3', 'S3'],
  AS: ['jump', 'AK', 'AS'],
};

const CLOSE_TWO = [16, 34];

// how far from the hero the raiders stand, so that the whole string lands with every weapon
const PLACES = {
  L3: CLOSE_TWO,
  L4: CLOSE_TWO,
  L5: CLOSE_TWO,
  K3: [22, 40],
  DA: [70],
  S1: [16],
  S2: [16, 74],
  S3: [16, 40],
};

// the spear's heavy blows throw a raider too far off for the knee, which meets one further on
const SPEAR_PLACES = { ...PLACES, S2: [34, 122] };

const placesWith = (weapon) => (weapon === 'spear' ? SPEAR_PLACES : PLACES);

const MOVE_KINDS = {
  light: ['L1', 'L2', 'L3', 'L4', 'L5', 'LLK', 'UL', 'DL'],
  heavy: ['K1', 'K2', 'K3', 'C1', 'C2', 'UK'],
  air: ['DA', 'AL', 'AL2', 'AL3', 'AK', 'ADK', 'ADL'],
  special: TECHNIQUE_ORDER,
};

const moveDemo = ({ id, kind, moves, weapon }) => ({
  id,
  kind,
  name: moves[id].name,
  steps: MOVE_STEPS[id],
  raiders: placesWith(weapon)[id],
  weapon,
});

export function moveDemosOf(heroId, weapon) {
  const moves = heroMoves(heroId, weapon);
  const demos = Object.entries(MOVE_KINDS).flatMap(([kind, ids]) =>
    ids.map((id) => moveDemo({ id, kind, moves, weapon })),
  );

  return [...demos, { ...ultimateDemo(heroId), kind: 'ultimate', weapon }];
}
