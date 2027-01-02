import { HANGING } from '../../../data/enemies/prism-hunter-places.js';
import { lerp, smoothstep } from '../../../lib/math.js';
import { groundAt } from '../../stage/terrain.js';
import { addBurst } from '../../summons/bursts.js';
import { glassChips } from './chips.js';

const COUNT = 3;
const COMES_HOME = 0.24;
const IS_HOME = 2.5;
const TURNS_FOR = 5;
const FALLS = 0.28;
const LIES = 8;

// one is `under` the floor till it rises, `hangs` beside him or flies where it is sent, and at his end `falls`
export const freshMirrors = () =>
  Array.from({ length: COUNT }, () => ({
    ...{ state: 'under', x: 0, y: 0, vy: 0, left: null },
    ...{ look: 'hangs', turns: 0, isCracked: false },
  }));

export function hangingAt(boss, i) {
  const { pose, above } = boss.duel;
  const [strip, frame] = pose;
  const [behind, up] = HANGING[strip][frame][i];

  return { x: boss.x - boss.facing * behind, y: boss.y - above - up };
}

function flyOut(mirror, { x, y, share }) {
  mirror.left ??= { x: mirror.x, y: mirror.y };
  mirror.x = lerp(mirror.left.x, x, smoothstep(share));
  mirror.y = lerp(mirror.left.y, y, smoothstep(share));

  return share < 1 ? 'turned' : 'faces';
}

function comeHome(boss, mirror, i) {
  const home = hangingAt(boss, i);
  mirror.left = null;
  mirror.x += (home.x - mirror.x) * COMES_HOME;
  mirror.y += (home.y - mirror.y) * COMES_HOME;
  const far = Math.max(Math.abs(home.x - mirror.x), Math.abs(home.y - mirror.y));
  if (far < IS_HOME) {
    Object.assign(mirror, home);
  }

  return far < IS_HOME || mirror.look === 'hangs' ? 'hangs' : 'turned';
}

function fall(game, mirror) {
  const floor = groundAt(game.terrain, mirror.x) - LIES;
  mirror.vy += FALLS;
  mirror.y = Math.min(floor, mirror.y + mirror.vy);
  if (mirror.y === floor) {
    mirror.state = 'gone';
    addBurst(game, { sprite: 'hunterShatter', x: mirror.x, y: floor });
    glassChips(game, { x: mirror.x, y: floor, count: 12, spread: 8, up: 2.6 });
    game.io.sfx('hunterMirrorBreaks', false, { x: mirror.x });
  }
}

function turn(mirror, look) {
  mirror.turns = look === mirror.look ? Math.max(0, mirror.turns - 1) : TURNS_FOR;
  mirror.look = look;
}

export function moveMirrors(game, boss) {
  boss.duel.mirrors.forEach((mirror, i) => {
    if (mirror.state === 'falls') {
      fall(game, mirror);
    } else if (mirror.state === 'hangs') {
      const spot = boss.duel.sent[i];
      turn(mirror, spot ? flyOut(mirror, spot) : comeHome(boss, mirror, i));
    }
  });
}

export function raiseMirror(boss, i, share) {
  const mirror = boss.duel.mirrors[i];
  const home = hangingAt(boss, i);
  const eased = smoothstep(share);
  Object.assign(mirror, { state: share < 1 ? 'rises' : 'hangs', x: home.x, look: 'hangs' });
  mirror.y = lerp(boss.y + 12, home.y, eased);
}

export function crackMirror(game, mirror) {
  mirror.isCracked = true;
  addBurst(game, { sprite: 'hunterShatter', x: mirror.x, y: mirror.y });
  glassChips(game, { x: mirror.x, y: mirror.y, count: 14, spread: 6, up: 2.4 });
  game.io.sfx('hunterMirrorCracks', false, { x: mirror.x });
}
