import { FX_COLORS } from '../../art/fx-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';

const PIECE = 16;

export function createCrumbles(crumbles = []) {
  return crumbles.map((crumble) => ({ ...crumble, state: 'whole', time: 0 }));
}

const isDeck = (deck, { x, width }) => deck.x === x && deck.width === width;

// the ledge gives way: its deck leaves the run's terrain (a new list, so its picture is laid again
// without it), its block is marked gone, and its stones fall as the roots' blocks do
function giveWay(game, crumble) {
  const { platform, block } = crumble;
  const terrain = game.terrain;
  const gone = block ? [...(terrain.gone ?? []), block] : (terrain.gone ?? []);
  const platforms = terrain.platforms.filter((deck) => !isDeck(deck, platform));
  game.terrain = { ...terrain, platforms, gone };

  for (let x = platform.x + PIECE / 2; x < platform.x + platform.width; x += PIECE) {
    game.fallingBlocks.push({
      x,
      trigger: Infinity,
      stays: false,
      ceiling: platform.y,
      floor: 260,
      state: 'falling',
      time: 0,
      y: platform.y + PIECE,
    });
  }

  addDust(game, {
    x: platform.x + platform.width / 2,
    y: platform.y,
    count: 12,
    color: FX_COLORS.rootDust,
  });
  shake(game, 4, 16);
  game.io.sfx('crumble', false, { x: platform.x });
  Object.assign(crumble, { state: 'gone', time: 0 });
}

// the zone's boss worn down to its share (`below`) sets the warning off
function bossWorn(game, crumble) {
  const boss = game.boss;

  return game.stage.zoneIndex === crumble.zone && boss && boss.hp / boss.maxHp <= crumble.below;
}

export function updateCrumbles(game) {
  for (const crumble of game.crumbles ?? []) {
    if (crumble.state === 'whole' && bossWorn(game, crumble)) {
      Object.assign(crumble, { state: 'warning', time: 0 });
      shake(game, 1, crumble.warn);
      game.io.sfx('creak', false, { x: crumble.platform.x });
    } else if (crumble.state === 'warning' && ++crumble.time >= crumble.warn) {
      giveWay(game, crumble);
    }
  }
}
