import { standingShores } from '../../hazards/topples.js';
import { ledgeBehind } from './climb.js';
import { standStill, walk } from './movement.js';

// how far off a raider sees a timber worth waiting by, and how near it he stops
const SEES = 120;
const AT_IT = 5;

// what still holds something up: a prop under a stone, the shores under a leaning tower. None of
// them looks up as a prop gives, so the block the hero brings down still finds them there
function heldUpAt({ timberProps = [], topples = [] }) {
  const props = timberProps.filter(({ state }) => state !== 'fallen');

  return [...props, ...topples.flatMap(standingShores)].map(({ x }) => x);
}

function loiterSpot(game, raider) {
  const near = heldUpAt(game).filter((x) => Math.abs(x - raider.x) <= SEES);

  return near.length
    ? near.reduce((best, x) => (Math.abs(x - raider.x) < Math.abs(best - raider.x) ? x : best))
    : null;
}

// a raider waiting his turn does it under what the timbers hold up, so a hero who comes at him
// stands there too; true when he had somewhere to go
export function loiter(game, raider) {
  const spot = loiterSpot(game, raider);
  if (spot === null) {
    return false;
  }

  const ahead = (spot - raider.x) * raider.facing;
  if (Math.abs(ahead) <= AT_IT || (ahead < 0 && ledgeBehind(game.terrain, raider))) {
    standStill(raider);
  } else {
    walk(raider, Math.sign(ahead), 0.8);
  }

  return true;
}
