import { missionOf } from '../stage/mission.js';
import { STEP_UP, floorBelow } from '../stage/terrain.js';
import { wayIn } from './reach.js';
import { nudge } from './terrain-motion.js';

const isOnFoot = ({ side, airborne, def }) => side === 'enemy' && !airborne && !def.boss;

const hangsOut = (terrain, { x, y, facing }, stride) =>
  floorBelow(terrain, x + facing * stride, y) - y > STEP_UP;

function strideBack({ terrain }, raider, strides) {
  const stride = strides[raider.def.sprite] ?? strides.usual;
  if (hangsOut(terrain, raider, stride)) {
    raider.vx = 0;
    nudge(terrain, raider, -raider.facing);
  }
}

// a foot stepped out in a strike stood in the air past the edge of a deck or a step: where the mission says how far
// the raider of each sheet steps (`strides`), he is drawn back until there is floor under it, as is one a blow has sent
// there
export function keepFeetOnFloor(game) {
  const road = missionOf(game);
  const { terrain } = game;
  const { strides } = road;
  if (!strides) {
    return;
  }

  for (const raider of game.fighters.filter(isOnFoot)) {
    if (raider.state === 'attack') {
      strideBack(game, raider, strides);
    } else if (raider.state === 'hurt') {
      nudge(terrain, raider, wayIn({ terrain, road }, raider) * raider.facing);
    }
  }
}
