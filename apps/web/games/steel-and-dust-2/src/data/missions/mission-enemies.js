import { BOSS_KITS } from '../enemies/boss-kits/index.js';
import { ENEMY_MOVES } from '../enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../enemies/enemy-types.js';
import { LEAP_SHEET } from '../enemies/neak-pean-sheets.js';
import { missionAt } from './index.js';

function kitMoves(kit) {
  const skills = kit.skills.map((skill) => skill.move);
  const swaps = Object.values(kit.phaseTwo?.swaps ?? {});
  const opener = kit.phaseTwo?.opener ? [kit.phaseTwo.opener] : [];
  const ultimate = kit.ultimate ? [kit.ultimate.move] : [];

  return [...kit.close.moves, ...skills, ...swaps, ...ultimate, ...opener];
}

// the raiders a boss calls onto the road itself, as the Gnoll Packlord's howls bring hounds
function calledIn(kind) {
  const kit = BOSS_KITS[kind];

  return kit ? kitMoves(kit).flatMap((id) => ENEMY_MOVES[id].packKind ?? []) : [];
}

// a boss of two bodies brings his twin
const bodiesOf = (kind) => [kind, ENEMY_TYPES[kind].twin ?? []].flat();

// a wave's raiders, the ones it has standing about from the start, and those it adds from Normal on
const kindsOf = ({ kinds = [], standing = [], fromNormal }) => [
  ...kinds,
  ...standing.map(({ kind }) => kind),
  ...(fromNormal ? kindsOf(fromNormal) : []),
];

const waveKinds = ({ waves, exit }) => [...waves, ...(exit?.fights ?? [])].flatMap(kindsOf);

// a raider whose arms break has a sheet for each state of them (`otherSprites`)
const sheetsOf = ({ sprite, otherSprites = [] }) => [sprite, ...otherSprites];

// every kind that can walk onto a mission's road: its waves (its mid-bosses and boss among them)
// and those who come aboard its rides, the reinforcements its raiders and a war horn call, and a pack a boss howls in
export function missionEnemyKinds(index) {
  const mission = missionAt(index);
  const waves = mission.zones.flatMap(waveKinds).flatMap(bodiesOf);
  const carved = (mission.wallPlaces ?? []).map(({ kind }) => kind);
  const kinds = new Set([...waves, ...mission.reinforcements, ...carved]);
  for (const kind of [...kinds]) {
    calledIn(kind).forEach((called) => kinds.add(called));
  }

  return kinds;
}

const leapsAboard = ({ exit }) => (exit?.fights ?? []).some(({ leaps }) => leaps);

// the sprite sheets those kinds are drawn from: their own, and the one of the raiders who leap aboard
// a ride
export function missionEnemySheets(index) {
  const sheets = [...missionEnemyKinds(index)].flatMap((kind) => sheetsOf(ENEMY_TYPES[kind]));
  const leaps = missionAt(index).zones.some(leapsAboard) ? [LEAP_SHEET] : [];

  return new Set([...sheets, ...leaps]);
}
