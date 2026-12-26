import { STRANDED, TOSS } from '../../data/gallop-run.js';
import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { spillPieces } from '../items/loot-pieces.js';

function callOut(gallop) {
  const { run, stranded } = gallop;
  const due = STRANDED.filter(({ beat }) => beat <= run.beat).slice(stranded.length);
  for (const { ahead, ...person } of due) {
    stranded.push({ ...person, at: run.way + ahead, thrown: null });
  }
}

export const strandedX = ({ run }, raft, { at }) => raft.x + at - run.way;

export const untilThrow = ({ run }, raft, { at }) => at - run.way - TOSS.reach - raft.width / 4;

// a basket swung over the water, onto the deck by whoever fights there or up on the thatch
function toss(game, gallop, { raft, person }) {
  const [along, high] = person.hand;
  const from = strandedX(gallop, raft, person) + along;
  const near = heroNear(game, raft.x + raft.width / 2).x - raft.x;

  person.thrown = 0;
  gallop.tosses.push({
    from: from - raft.x,
    high,
    to: clamp(near + 14, ...(person.onRoof ? TOSS.roof : TOSS.deck)),
    up: person.onRoof ? raft.y - raft.roofs[0].y : 0,
    gift: person.gift,
    time: 0,
  });
  game.io.sfx('go', false, { x: from, vol: 0.5 });
}

function burst(game, raft, { to, up, gift }) {
  const x = raft.x + to;
  spillPieces(game, { kinds: gift, x, y: raft.y - up - 4, spread: TOSS.spread });
  game.io.sfx('break', false, { x, vol: 0.7 });
}

export function tossAt({ from, high, to, time, up = 0 }) {
  const share = time / TOSS.ticks;

  return {
    x: from + (to - from) * share,
    rise: high * (1 - share) + up * share + TOSS.height * 4 * share * (1 - share),
  };
}

export function updateStranded(game, gallop, raft) {
  callOut(gallop);
  for (const person of gallop.stranded) {
    if (strandedX(gallop, raft, person) < raft.x + TOSS.clear) {
      person.clear = (person.clear ?? -1) + 1;
    }

    if (person.thrown !== null) {
      person.thrown += 1;
    } else if (person.gift && untilThrow(gallop, raft, person) < 0) {
      toss(game, gallop, { raft, person });
    }
  }

  for (const basket of gallop.tosses) {
    basket.time += 1;
    if (basket.time === TOSS.ticks) {
      burst(game, raft, basket);
    }
  }

  gallop.tosses = gallop.tosses.filter(({ time }) => time < TOSS.ticks);
}
