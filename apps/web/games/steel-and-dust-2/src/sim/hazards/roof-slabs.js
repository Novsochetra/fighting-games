import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { SLAB, ROOF_DROP } from '../../data/slabs.js';
import { applyHit } from '../combat/apply-hit.js';
import { leaveGround } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { fxBetween } from '../fx/fx-random.js';
import { addDust } from '../fx/particles.js';
import { throwLump } from '../fx/rubble.js';
import { dropWithFloor } from '../items/drop-with-floor.js';
import { floorBelow } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';

const LUMP_EVERY = 9;
const DUST_EVERY = 12;

// a weak stone of a roof: a deck of its own over an open bay, none to drop through by oneself
export const roofDeck = ({ x, y, halfWidth }) => ({
  x: x - halfWidth,
  y,
  width: halfWidth * 2,
  kind: 'weakStone',
  afloat: true,
});

export const slabDecks = (slabs = []) => slabs.flatMap(({ deck }) => (deck ? [deck] : []));

// knocked off his feet with the stones and hurt by where he lands: the hero's hit, and a bonus
function dropRaider(game, slab, raider) {
  const attacker = hazardAttacker({ x: slab.x, direction: 1, side: 'player' }, 'none');
  game.score += SLAB.fallBonus;
  applyHit(game, {
    attacker,
    target: raider,
    move: ROOF_DROP.raider,
    x: raider.x,
    y: raider.y - 12,
  });
}

function scatterStones(game, { x, y, halfWidth }) {
  for (let offset = -halfWidth + 4; offset < halfWidth; offset += LUMP_EVERY) {
    throwLump(game, { x: x + offset, y, vx: offset * 0.03, vy: -1.2, debris: 'roofDebris' });
  }
}

const roomUnder = ({ y, floor }) => Math.max(0, floor - y - SLAB.foot);

// how far its stones have come down since it broke, never past the floor their feet land on
export const stonesDrop = (slab) =>
  Math.min(0.5 * SLAB.gravity * slab.time * slab.time, roomUnder(slab));

// they are seen to strike it before they burst
export const stonesAreDown = (slab) =>
  slab.time >= Math.ceil(Math.sqrt((2 * roomUnder(slab)) / SLAB.gravity)) + SLAB.strikes;

export function burstOnFloor(game, { x, floor, halfWidth }) {
  for (let i = 0; i < SLAB.lumps; i++) {
    throwLump(game, {
      x: x + fxBetween(game, -halfWidth, halfWidth) * 0.8,
      y: floor - fxBetween(game, 2, SLAB.foot - 6),
      vx: fxBetween(game, -1.5, 1.5),
      vy: fxBetween(game, -2.8, -0.6),
      debris: 'roofDebris',
    });
  }

  for (let offset = -halfWidth; offset <= halfWidth; offset += DUST_EVERY) {
    addDust(game, { x: x + offset, y: floor, count: 3, color: FX_COLORS.rootDust });
  }

  shake(game, 2, 8);
  game.io.sfx('heavy', false, { x });
}

// the stones go and everyone on them goes too, down to the floor under the roof, which is real
// ground: a raider thrown and hurt, a hero or a boss on his feet, none the worse for it
export function fallToFloor(game, slab, standing) {
  const { platforms } = game.terrain;
  platforms.splice(platforms.indexOf(slab.deck), 1);
  slab.floor = floorBelow(game.terrain, slab.x, slab.y);
  dropWithFloor(game, slab);
  scatterStones(game, slab);

  const raiders = standing.filter(
    ({ side, def, state }) => side === 'enemy' && !def.boss && state !== 'ko',
  );
  for (const raider of raiders) {
    dropRaider(game, slab, raider);
  }

  for (const fighter of standing.filter(({ airborne }) => !airborne)) {
    leaveGround(fighter);
  }

  if (raiders.length) {
    addFloatText(game, { x: slab.x, y: slab.y - 64, text: 'Fell through!', color: COLORS.gold });
  }
}
