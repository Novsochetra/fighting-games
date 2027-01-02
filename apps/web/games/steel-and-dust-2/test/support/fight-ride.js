import { layoutMission } from '../../src/data/missions/layout.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { openExit } from '../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame } from './test-game.js';

export const FIGHT_LIFT = {
  kind: 'lift',
  at: 992,
  width: 112,
  arriveAt: 32,
  ride: 160,
  ease: [20, 20],
  standAboard: true,
  fights: [
    { at: 0.3, kinds: ['knife', 'grunt'], from: 'water' },
    { at: 0.7, kinds: ['knife'], from: 'ledge', first: 'right' },
  ],
};

// a road of two zones joined by a lift that raiders come aboard, laid over the first mission's
export function fightRoad(exit = FIGHT_LIFT) {
  const flat = [
    [-300, 0],
    [1152, 0],
  ];
  const zone = { screens: 3, ground: flat, waves: [['knife']] };

  return layoutMission(
    {
      name: 'Lift',
      theme: 'taProhm',
      boss: 'guardian',
      reinforcements: ['knife'],
      crates: ['ration'],
      props: [],
      endWall: 'angkorWatDoor',
      zones: [{ ...zone, exit }, zone, { boss: 'guardian' }],
    },
    0,
  );
}

// the first zone cleared, the camera on its last screen and the heroes on the deck; `leave` puts
// the game's own first mission back
export function fightRideGame({ partner = null, exit, ...options } = {}) {
  const first = MISSIONS[0];
  MISSIONS[0] = fightRoad(exit);

  const game = createTestGame(options);
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, 0);
  startPlay(game);
  game.gateRun = null;

  const [zone] = MISSIONS[0].zones;
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;

  const middle = zone.exit.x + zone.exit.width / 2;
  stand(game, game.player, middle);
  if (game.partner) {
    stand(game, game.partner, middle - 20);
  }

  const leave = () => {
    MISSIONS[0] = first;
  };

  return { game, zone, exit: zone.exit, leave };
}
