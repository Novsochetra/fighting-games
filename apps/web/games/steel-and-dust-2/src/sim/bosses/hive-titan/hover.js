import { clamp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { HANDS_APART, HOVER, OFFERED, easeTo, inside } from './duel.js';
import { playPose, show } from './poses.js';

// inward only a little, so that he does not cover the black sun
const REACHES_IN = 5;
const REACHES_OUT = 16;

function hoverHand(game, duel, hand) {
  const home = duel.want.x + hand.side * HANDS_APART;
  const after = (heroNear(game, hand.x).x - home) * hand.side * 0.14;
  const reach = hand.side * clamp(after, -REACHES_IN, REACHES_OUT);

  const beat = duel.time * 0.045 + hand.side * 1.1;
  const x = inside(duel, home + reach + Math.sin(beat * 0.7) * 4);
  const up = duel.offers ? OFFERED : HOVER + hand.aside;
  const y = duel.floor - up + Math.sin(beat) * 3.5;

  easeTo(hand, { x, y }, { share: 0.1, most: 7 });
  hand.aside = Math.max(0, hand.aside - 2);
  show(hand, duel.offers ? 'core' : 'hang');
}

export function moveParts(game, duel, held) {
  const { hands, struck } = duel;
  for (const hand of hands) {
    if (!held.includes(hand) && !struck.includes(hand)) {
      hoverHand(game, duel, hand);
    }
  }

  if (duel.carried) {
    return;
  }

  const { face, want, time } = duel;
  want.y += Math.sin(time * 0.05) * 1.6;
  want.x += clamp((heroNear(game, face.x).x - want.x) * 0.05, -7, 7);
  easeTo(face, want, { share: 0.09, most: 5 });
}

// how far a part went in this tick: its thruster burns by it
function follow(part) {
  const { x, y, lastX = x, lastY = y } = part;
  Object.assign(part, { dx: x - lastX, dy: y - lastY, lastX: x, lastY: y });
}

export function poseParts(duel) {
  const { face, hands } = duel;
  show(face, duel.look);
  for (const part of [face, ...hands]) {
    playPose(part);
    follow(part);
  }
}
