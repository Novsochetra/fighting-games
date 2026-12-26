import { VIEW_WIDTH } from '../../config.js';
import { ARRIVAL } from '../../data/gallop-balaha.js';
import { BALAHA } from '../../data/gallop-run.js';
import { shake } from '../fx/camera-fx.js';
import { leadHero } from '../coop/heroes.js';
import { allAboard, heroAboard } from './aboard.js';
import { stride } from './gait.js';
import { idle, perform } from './poses.js';
import { addPrint } from './prints.js';

// this far past the screen's edge none of him shows
const OFF = 50;

export const berthOf = (raft, { lead }) => raft.x + raft.width + lead;

// the zone before is won, and the landing's gong is struck; a run taken up again further on, past the
// lake, never calls him
export function waitUntilCalled({ game, gallop, horse }) {
  if (game.stage.zoneIndex === gallop.index && leadHero(game).x < gallop.lake.to) {
    horse.mode = 'far';
    game.io.sfx('gong', false, { x: gallop.lake.from });
  }
}

export function farRun({ horse }) {
  horse.gait += BALAHA.far.pace;
  if (horse.clock >= BALAHA.far.ticks) {
    horse.mode = 'near';
  }
}

function turnOutOfSight(game, gallop) {
  const { clock } = gallop.horse;
  const right = game.camera.x + VIEW_WIDTH;
  if (clock === 1) {
    game.io.sfx('whinny', false, { x: right, vol: 0.5 });
  }

  if (BALAHA.rings.includes(clock)) {
    addPrint(gallop, { kind: 'ring', x: right - 6, y: BALAHA.waterY });
  }
}

// he runs in only where it can be seen: with his berth on the screen, or a hero already aboard
export function waitToBeSeen({ game, gallop, horse, raft }) {
  turnOutOfSight(game, gallop);
  const berth = berthOf(raft, horse);
  const right = game.camera.x + VIEW_WIDTH;
  const seen = heroAboard(game, raft) || right >= berth + BALAHA.seen;
  if (horse.clock >= BALAHA.turns && seen) {
    Object.assign(horse, { mode: 'coming', x: Math.max(right, berth) + OFF, facing: -1 });
    horse.y = BALAHA.waterY;
  }
}

export function approach({ game, gallop, horse, raft }) {
  stride(game, gallop, BALAHA.free);
  horse.x -= BALAHA.free;
  if (horse.x <= berthOf(raft, horse)) {
    Object.assign(horse, { mode: 'rearing', x: berthOf(raft, horse), pose: 'crouch' });
    game.io.sfx('whinny', false, { x: horse.x });
  }
}

function comeDown(game, gallop) {
  const { horse } = gallop;
  [-8, -2, 14].forEach((ahead, i) => {
    const kind = i === 1 ? 'ring' : 'fan';
    const facing = i ? -1 : 1;
    addPrint(gallop, { kind, x: horse.x + ahead, y: horse.y, facing });
  });

  shake(game, 2.5, 14);
  game.io.sfx('splash', false, { x: horse.x, vol: 0.8 });
}

export function rear({ game, gallop, horse }) {
  const now = perform(horse, ARRIVAL);
  if (!now) {
    Object.assign(horse, { mode: 'waiting', facing: 1, pose: 'stand', hop: 0 });
  } else if (now.step.lands && now.at === 0) {
    comeDown(game, gallop);
  }
}

export function comeOver({ game, horse, raft }) {
  horse.pose = idle(horse);
  horse.x = berthOf(raft, horse);
  const waitsFor = allAboard(game, raft) ? BALAHA.ties : BALAHA.patience;
  if (raft.sailing && horse.clock >= waitsFor) {
    Object.assign(horse, { mode: 'pulling', heavyTo: horse.gait + BALAHA.heavy.frames });
  }
}
