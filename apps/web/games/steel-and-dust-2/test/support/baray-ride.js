import { afterAll } from 'vitest';
import { layoutMission } from '../../src/data/missions/layout.js';
import { boatIn } from '../../src/data/missions/ambushes.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { createTestGame, runTicks } from './test-game.js';

export const DECK = 72;

// a road of no mission: a dike, a dry lake crossed on an elephant with carts in chase, a windy wall, a
// moat crossed on a raft with nobody to fight, and a boss
export const RIDE_SPEC = {
  name: 'The Ride',
  theme: 'banteaySrei',
  boss: 'pheh',
  lootFalls: true,
  reinforcements: ['knife'],
  crates: ['ration'],
  props: [],
  entry: 'kohRongDoorOut',
  endWall: 'banteaySreiDoor',
  zones: [
    {
      label: 'The Dike',
      screens: 1,
      ground: [
        [60, 0],
        [300, DECK],
        [384, DECK],
      ],
      waves: [['knife']],
    },
    {
      label: 'The Dry Bed',
      screens: 4,
      ground: [
        [-300, DECK],
        [1536, DECK],
      ],
      lake: [120, 1448],
      deck: DECK,
      dry: true,
      wallow: [712, 920, 0.45],
      dustDevils: [{ at: 608 }],
      raiderBoat: 'oxCart',
      boats: ['elephant'],
      waves: [
        { ...boatIn(['runner', 'knife']), at: 384, from: 'left' },
        { ...boatIn(['hauler', 'runner', 'sling']), at: 560 },
        { ...boatIn(['shield', 'runner', 'hauler', 'knife']), at: 1000 },
        { ...boatIn([]), at: 1336 },
      ],
    },
    {
      label: 'The Windy Wall',
      screens: 2,
      ground: [
        [-300, DECK],
        [100, DECK],
        [400, 0],
        [768, 0],
      ],
      wind: { strength: -0.5, period: 200, gust: 120, warn: 40, cover: [] },
      waves: [['knife']],
    },
    {
      label: 'The Moat',
      screens: 1.5,
      lake: [84, 468],
      piers: ['pkFerryPostNear', 'pkFerryPostFar'],
      boats: ['ropeRaft'],
      waves: [boatIn([])],
    },
    { label: 'The Court', boss: 'pheh' },
  ],
};

export const RIDE = layoutMission(RIDE_SPEC, MISSIONS.length);
export const [DIKE, BED, WALL, MOAT, COURT] = RIDE.zones.map((_, index) => index);

export function useRide() {
  MISSIONS.push(RIDE);
  afterAll(() => {
    MISSIONS.pop();
  });
}

export const convoyBoat = (game, zone) =>
  game.boats.find((boat) => !boat.raiders && boat.convoy === zone);
export const cartsOf = (game) => game.boats.filter((boat) => boat.raiders);
export const raidersOf = (game) =>
  game.fighters.filter(({ side, state }) => side === 'enemy' && state !== 'ko');

// the hero on the near bank of a zone's lake, the zones before it behind them
export function rideGame(zone, { coop = false } = {}) {
  const sounds = [];
  const game = createTestGame({ io: { sfx: (key) => sounds.push(key) } });
  if (coop) {
    startCoop(game, 'antler');
  }

  selectMission(game, RIDE.index);
  startPlay(game);
  game.gateRun = null;
  game.stage.zoneIndex = zone;
  const boat = convoyBoat(game, zone);
  const heroes = game.partner ? [game.player, game.partner] : [game.player];
  heroes.forEach((hero, i) => {
    Object.assign(hero, { x: boat.x - 14 - i * 20, y: boat.y, facing: 1, airborne: false });
    Object.assign(hero, { state: 'idle', entering: false });
  });
  game.camera.x = boat.x - 170;
  sounds.length = 0;

  return { game, boat, sounds };
}

export function keepAlive(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    for (const hero of [game.player, game.partner].filter(Boolean)) {
      hero.hp = hero.maxHp;
    }

    runTicks(game, 1);
    each(game, i);
  }
}
