import { VIEW_WIDTH } from '../../config.js';
import { heroesOf, inFight } from '../coop/heroes.js';
import { missionOf } from './mission.js';
import { startRide } from './ride.js';

const ON_FOOT = new Set(['idle', 'walk', 'run']);

// a zone's exit once it is cleared: its lift lights up, or its floor starts to give, and the
// camera holds the zone's last screen, where it stands, until every hero steps onto it
export function openExit(game, zone) {
  game.stage.exit = { phase: 'wait', time: 0, zone: game.stage.zoneIndex };
  game.arena = { left: zone.right - VIEW_WIDTH, right: zone.right };
  game.io.sfx('go');
}

export const exitWaiting = (game) => game.stage.exit?.phase === 'wait';

export const isRiding = (game) => game.stage.exit?.phase === 'ride';

// how far in from either end of the deck a hero must stand: one number, or its own for each end
const insetsOf = ({ board = 0 }) => (Array.isArray(board) ? board : [board, board]);

function standsOn(hero, exit) {
  const [left, right] = insetsOf(exit);
  const aboard = hero.x >= exit.x + left && hero.x <= exit.x + exit.width - right;

  return !hero.airborne && ON_FOOT.has(hero.state) && aboard;
}

// one who has just fallen may be up again in a moment: a road that goes on without the fallen
// (`leavesFallen`) waits to see it, or he would be set on his feet by the ride with no life in him
const mayYetRise = (hero) => hero.state === 'ko' && !hero.out && !hero.away;

const waitsForFallen = (game) =>
  Boolean(missionOf(game).leavesFallen) && heroesOf(game).some(mayYetRise);

// the ride waits for the camera to settle on the last screen, so the heroes reach the next zone
// exactly where they stood on the screen
export function everyHeroAboard(game, exit) {
  const fighting = heroesOf(game).filter(inFight);
  const settled = game.camera.x === exit.fromCameraX;

  return (
    settled &&
    fighting.length > 0 &&
    !waitsForFallen(game) &&
    fighting.every((hero) => standsOn(hero, exit))
  );
}

export function updateExit(game, zone) {
  const wait = game.stage.exit;
  wait.time++;
  if (everyHeroAboard(game, zone.exit)) {
    startRide(game, zone.exit);
  }
}
