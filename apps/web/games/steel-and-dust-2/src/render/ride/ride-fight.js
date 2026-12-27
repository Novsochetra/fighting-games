import { isOnRope } from '../../sim/stage/ride-leap.js';
import { drawInFront } from '../draw-in-front.js';

// what a fight on a ride's deck throws up, all of it drawn with the deck
const NOTHING = {
  projectiles: [],
  shockwaves: [],
  summons: [],
  particles: [],
  effects: [],
  floaters: [],
  loot: [],
  chests: [],
};

// the zones left and ahead are drawn without the fight, which stands where the heroes will land and
// would show there a second time as that zone scrolls in
export const sceneWithoutFight = (scene, ride) =>
  ride.fights ? { ...scene, game: { ...scene.game, ...NOTHING } } : scene;

// only the heroes ride, and the raiders who came aboard with those on their way over the deck's
// end; whoever already waits in the zone ahead is drawn there, in its band
export const fightersAboard = (game, ride) => [
  ...game.fighters.filter((fighter) => fighter.side === 'player' || fighter.onRide),
  ...(ride.boarders ?? [])
    .filter((boarder) => boarder.wait === 0 || isOnRope(boarder))
    .map(({ raider }) => raider),
];

// the loot about lies in a zone's band, which draws it, but for what a fight leaves on the deck
export const gameAboard = (game, ride) => ({
  ...game,
  fighters: fightersAboard(game, ride),
  ...(!ride.fights && { loot: [], chests: [] }),
});

export function drawFightOver(painter, { game, view, ride }) {
  if (ride.fights) {
    drawInFront(painter, { game, view, riders: false });
  }
}
