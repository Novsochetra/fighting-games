import { FX_COLORS } from '../../art/fx-colors.js';
import { WADE_COLORS } from '../../art/lake-colors.js';
import { PIECE_CRUMBS } from '../../data/goods-pieces.js';
import { POOL_LEVEL, waterAt } from '../../data/missions/moats.js';
import { floorBelow } from '../stage/terrain.js';
import { fxBetween, fxRandom } from './fx-random.js';

const GRAVITY = 0.24;
const LIFE = 90;

const pick = (game, list) => list[Math.floor(fxRandom(game) * list.length)];

// `debris` names its three tones in FX_COLORS, light first
export function throwLump(game, { x, y, vx, vy, debris }) {
  game.particles.push({
    kind: 'lump',
    x,
    y,
    vx,
    vy,
    size: pick(game, [1, 1, 2, 2, 3]),
    turn: Math.floor(fxRandom(game) * 4),
    bounced: false,
    resting: false,
    life: LIFE - Math.floor(fxBetween(game, 0, 30)),
    maxLife: LIFE,
    color: FX_COLORS[debris][1],
    tones: FX_COLORS[debris],
  });
}

function land(particle, floor) {
  const bounce = { vy: particle.vy * -0.35, vx: particle.vx * 0.5, bounced: true };

  Object.assign(particle, { y: floor }, particle.bounced ? { resting: true } : bounce);
}

function lump(particle, terrain) {
  if (particle.resting) {
    return;
  }

  const lastY = particle.y;
  particle.vy += GRAVITY;
  particle.x += particle.vx;
  particle.y += particle.vy;

  const floor = floorBelow(terrain, particle.x, lastY);
  if (particle.y >= floor) {
    land(particle, floor);
  }
}

function deadwood(particle, terrain) {
  if (particle.wait > 0) {
    particle.wait--;

    return;
  }

  lump(particle, terrain);
}

const isOver = (x) => (span) => x >= span.from && x < span.to;

const waterUnder = ({ x, shallows }, terrain) =>
  shallows.some(isOver(x)) ? POOL_LEVEL : (waterAt(terrain, x)?.level ?? Infinity);

// a piece of goods lies flat once it has come down, or goes in crumbs as it falls past `goesAt`, and one that comes down on
// water goes under in a leaping drop
function piece(particle, terrain) {
  lump(particle, terrain);
  if (particle.y >= particle.goesAt) {
    particle.life = Math.min(particle.life, PIECE_CRUMBS);
  }

  const level = waterUnder(particle, terrain);
  if (particle.y > level) {
    Object.assign(particle, { kind: 'drop', level, y: level - 1, vy: -1.6, vx: particle.vx / 3 });
    Object.assign(particle, { life: 24, maxLife: 24, color: WADE_COLORS.foam });
  }
}

export const RUBBLE_MOVERS = { lump, deadwood, piece };
