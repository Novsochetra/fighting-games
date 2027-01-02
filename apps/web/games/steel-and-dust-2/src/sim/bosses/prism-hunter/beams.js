import { HIGH_BEAM, LOW_BEAM } from '../../../data/enemies/prism-hunter-beats.js';
import { HIGH_BEAM_HIT, LOW_BEAM_HIT } from '../../../data/enemies/prism-hunter-hits.js';
import { BEAM_AT } from '../../../data/enemies/prism-hunter-places.js';
import { passes, shareOf } from './duel.js';
import { FADES, legsThrough, mouthOf, shineAlong } from './light.js';
import { atRest, faceHero, standOnFloor } from './place.js';

const PAST = 8;

const edgesOf = ({ duel, facing }) => {
  const ends = [duel.left - PAST, duel.right + PAST];

  return facing > 0 ? { behind: ends[0], before: ends[1] } : { behind: ends[1], before: ends[0] };
};

export function lowBeamWay(boss) {
  const mouth = mouthOf(boss);
  const { behind, before } = edgesOf(boss);
  const corner = { x: mouth.x + boss.facing * BEAM_AT.ahead, y: mouth.y };
  const foot = { x: corner.x, y: boss.y - BEAM_AT.lane };
  const [first, second, third] = legsThrough([mouth, corner, foot, { x: before, y: foot.y }]);

  return {
    mirrors: [corner, foot],
    legs: [first, second, third, { from: foot, to: { x: behind, y: foot.y } }],
  };
}

export function highBeamWay(boss) {
  const mouth = mouthOf(boss);

  return { legs: legsThrough([mouth, { x: edgesOf(boss).before, y: mouth.y }]) };
}

function aimLance(game, boss, act, { opens, fires, burns }) {
  const { duel } = boss;
  standOnFloor(game, boss);
  if (act.age < opens) {
    faceHero(game, boss);
    duel.pose = ['aim', 0];
    return;
  }

  duel.pose = act.age < fires + burns + FADES ? ['aim', 1] : atRest(duel);
}

export function playLowBeam(game, boss, act) {
  const { opens, flies, fires, burns } = LOW_BEAM;
  aimLance(game, boss, act, LOW_BEAM);
  if (passes(act, 1)) {
    game.io.sfx('hunterOpens', false, { x: boss.x });
  }

  if (act.age < opens || act.age >= fires + burns + FADES) {
    return;
  }

  act.way ??= lowBeamWay(boss);
  const share = shareOf(act, opens, opens + flies);
  boss.duel.sent = act.way.mirrors.map((spot) => ({ ...spot, share }));
  if (passes(act, opens)) {
    game.io.sfx('hunterAims', false, { x: boss.x });
  }

  const { legs } = act.way;
  const beam = { legs, beats: LOW_BEAM, shows: opens, hit: LOW_BEAM_HIT, sound: 'hunterBeams' };
  shineAlong(game, boss, act, beam);
}

export function playHighBeam(game, boss, act) {
  aimLance(game, boss, act, HIGH_BEAM);
  act.way ??= highBeamWay(boss);
  if (passes(act, 1)) {
    game.io.sfx('hunterAims', false, { x: boss.x });
  }

  const { legs } = act.way;
  const beam = { legs, beats: HIGH_BEAM, shows: 0, hit: HIGH_BEAM_HIT, sound: 'hunterBeams' };
  shineAlong(game, boss, act, beam);
}
