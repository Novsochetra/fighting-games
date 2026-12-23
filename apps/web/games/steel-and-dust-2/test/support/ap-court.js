import { MISSIONS, MISSION_SPECS } from '../../src/data/missions/index.js';
import { layoutMission } from '../../src/data/missions/layout.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame } from './test-game.js';

export const THICKETS = [144, 240];
export const LEDGES = [
  { at: 40, width: 48 },
  { at: 296, width: 48 },
];
const PILLAR = 192;

// a court like the Fallen Sanctuary's: level in the middle, a shoulder at either side, two lintels on
// standing stones, two thickets of thorns and a pillar
export const COURT = {
  boss: 'ap',
  bossWaitsAt: 250,
  ground: [
    [-300, 16],
    [24, 16],
    [24, 0],
    [360, 0],
    [360, 16],
    [384, 16],
  ],
  platforms: LEDGES.map((ledge) => ({ ...ledge, top: 48, kind: 'lintel' })),
  fences: THICKETS,
  pillars: [PILLAR],
};

// her own court, as the road to it is written
export const SANCTUARY = MISSION_SPECS.find(({ theme }) => theme === 'bengMealea').zones.at(-1);

const flat = [
  [-300, 0],
  [384, 0],
];

function courtRoad(court) {
  return layoutMission(
    {
      name: 'Court',
      theme: 'banteaySrei',
      boss: 'ap',
      reinforcements: ['knife'],
      crates: ['ration'],
      props: [],
      endWall: 'banteaySreiDoor',
      zones: [{ screens: 1, ground: flat, waves: [['knife']] }, court],
    },
    0,
  );
}

// the court is laid over the game's first mission; `leave` puts that back
export function apCourt({ court = COURT, partner = null, at = 100, ...options } = {}) {
  const [first] = MISSIONS;
  MISSIONS[0] = courtRoad(court);

  const game = createTestGame(options);
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, 0);
  startPlay(game);
  game.gateRun = null;

  const zone = MISSIONS[0].zones[1];
  Object.assign(game.stage, { zoneIndex: 1, waveIndex: -1, roadFrom: zone.left });
  game.camera.x = zone.left;
  stand(game, game.player, zone.left + at);
  if (game.partner) {
    stand(game, game.partner, zone.left + at + 30);
  }

  const leave = () => {
    MISSIONS[0] = first;
  };

  return { game, zone, left: zone.left, leave };
}
