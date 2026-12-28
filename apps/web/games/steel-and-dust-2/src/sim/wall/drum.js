import { DRUM } from '../../data/wall-soldiers.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { wakeSoldier } from './places.js';

const soldiersOf = (game) =>
  game.fighters.filter((fighter) => fighter.def.goesHome && fighter.state !== 'ko');

function callOneMore(game, drummer) {
  if (drummer.beats % DRUM.calls === 0 && soldiersOf(game).length < DRUM.most) {
    wakeSoldier(game, { near: drummer.x });
  }
}

function beat(game, drummer) {
  drummer.beats = (drummer.beats ?? 0) + 1;
  drummer.beatAt = game.tickCount;
  for (const soldier of soldiersOf(game)) {
    if (soldier !== drummer && Math.abs(soldier.x - drummer.x) <= DRUM.reach) {
      soldier.quickened = DRUM.quick;
    }
  }

  addDust(game, { x: drummer.x + drummer.facing * 8, y: drummer.y - 20, count: 3 });
  game.io.sfx('boom', false, { vol: 0.45, rate: 1.5, x: drummer.x });
  shake(game, 1, 5);
  callOneMore(game, drummer);
}

function tap(game, drummer) {
  game.io.sfx('blunt', false, { vol: 0.4, rate: 0.8, x: drummer.x });
}

export const WALL_CUES = [
  [({ drumBeat }, time) => time === drumBeat?.at, beat],
  [({ drumBeat }, time) => Boolean(drumBeat?.taps.includes(time)), tap],
];
