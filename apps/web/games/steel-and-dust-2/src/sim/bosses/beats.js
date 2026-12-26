// the state of a boss who plays in beats: `from` and `stoodWith` are its health as its last beat began
// and as it began to stand after it, `struckClose` and `swam` what it has put in between beats
const BEGINS = { next: 0, turned: false, last: false, struckClose: false, swam: false };

export function beatsOf(boss) {
  boss.ai.beats ??= { ...BEGINS, from: null, stoodWith: null };

  return boss.ai.beats;
}

const share = ({ hp, maxHp }) => hp / maxHp;

const stageOf = ({ turned, next }, { due }) => (turned ? Math.min(next + 1, due.length - 1) : 0);

const markAt = ({ due }, stage) => due[Math.min(stage, due.length - 1)];

// what it cannot be struck under before its last part: never so high that a beat of its is proof against
// blows, even where a rest has left it low, and at rest nearly everything counts
function heldShare(state, { leant, maxHp }, { due, kept, part }) {
  const stage = stageOf(state, { due });
  if (leant) {
    return kept.rest[stage];
  }

  const below = due[stage + 1] ?? kept.beat[stage];
  const own = state.from === null ? below : state.from / maxHp - part;

  return Math.max(kept.beat[stage], Math.min(below, own));
}

export function heldHealth({ ai, move, maxHp }, kit) {
  const state = beatsOf({ ai });
  if (!kit?.beats || state.last) {
    return 0;
  }

  return Math.floor(maxHp * heldShare(state, { leant: move?.leant, maxHp }, kit.marks));
}

export function phaseOf({ turned, last }) {
  if (last) {
    return 'last';
  }

  return turned ? 'turned' : 'calm';
}

// between the turn and the last part it still has a wave, its drones and two leaps to show
const hasMoreToShow = (boss, kit) => {
  const { turned, last, next } = beatsOf(boss);

  return turned && !last && next < kit.beats.turned.length;
};

export const turnIsDue = (boss, kit) => !beatsOf(boss).turned && share(boss) <= kit.phaseTwo.below;

export function lastIsDue(boss, kit) {
  const { turned, last } = beatsOf(boss);
  const mayBegin = turned && !last && !hasMoreToShow(boss, kit);

  return mayBegin && share(boss) <= kit.ultimate.below;
}

// struck down to the mark of the beat it is at it loses no time: the fight goes on to the next
export function isHurried(boss, kit) {
  const state = beatsOf(boss);

  return !state.last && share(boss) <= markAt(kit.marks, stageOf(state, kit.marks));
}
