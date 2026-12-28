import { describe, expect, it } from 'vitest';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { VIEW, knockOutForGood, moveDownRoad, pairOn } from '../../support/fallen-pair.js';
import { PREAH_KHAN, walk } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

const PAIR = [300, 330];
const GOES_ON = 460;
const LONGEST_RIDE = 4000;
const boatOf = ({ boats }, zone) => boats.find(({ convoy }) => PREAH_KHAN.zones[convoy] === zone);
const seenBefore = ({ camera }, { x }) => camera.x + VIEW - x;

function rideAlone(game, boat) {
  walk(game, boat.x + 40);
  for (let i = 0; i < LONGEST_RIDE && boat.x < boat.mooring; i++) {
    game.fighters = game.fighters.filter(({ side }) => side === 'player');
    runTicks(game, 1);
  }
}

// Bug: the screen held both heroes on this road, so with one down for good the other stood at its edge for ever
describe('a hero of two who falls for good on the road to Preah Khan', () => {
  it.each(
    ['road', 'wall', 'gallery'].flatMap((scene) => [
      [scene, 'player', 'partner'],
      [scene, 'partner', 'player'],
    ]),
  )(
    'does not hold the other back in the zone of the %s: the %s falls, the %s goes on',
    (scene, down, up) => {
      const { game, zone } = pairOn(PREAH_KHAN, scene, PAIR);
      knockOutForGood(game, game[down]);
      const laid = game[down].x;
      moveDownRoad(game, game[up], zone.left + PAIR[1] + GOES_ON);

      expect(game[up].x).toBeCloseTo(zone.left + PAIR[1] + GOES_ON, 0);
      expect(seenBefore(game, game[up])).toBeGreaterThan(120);
      expect([game[down].x, game[down].state]).toEqual([laid, 'ko']);
    },
  );

  // Bug: a raider's blow could leave him here before he set off, and the walk down the road then ended 0.9 px early
  it('lets the other go all the way when a blow has moved him first', () => {
    const { game, zone } = pairOn(PREAH_KHAN, 'gallery', PAIR);
    knockOutForGood(game, game.partner);
    stand(game, game.player, zone.left + 309.1);
    moveDownRoad(game, game.player, zone.left + PAIR[1] + GOES_ON);

    expect(game.player.x).toBeCloseTo(zone.left + PAIR[1] + GOES_ON, 0);
  });

  it.each(['baray', 'moat'])('is left on the bank of the %s as the other rides over', (scene) => {
    const { game, zone } = pairOn(PREAH_KHAN, scene, [44, 24]);
    const boat = boatOf(game, zone);
    knockOutForGood(game, game.partner);
    const laid = zone.left + 20;
    Object.assign(game.partner, { x: laid, y: groundAt(game.terrain, laid) });
    rideAlone(game, boat);

    expect(boat.x).toBeGreaterThanOrEqual(boat.mooring);
    expect(game.player.y).toBe(boat.y);
    expect(seenBefore(game, game.player)).toBeGreaterThan(120);
    expect(game.partner.x).toBeCloseTo(laid, 0);
  });

  it.each(['baray', 'moat'])(
    'lies on the deck to the far bank of the %s, fallen aboard',
    (scene) => {
      const { game, zone } = pairOn(PREAH_KHAN, scene, [44, 24]);
      const boat = boatOf(game, zone);
      knockOutForGood(game, game.partner);
      const spot = game.partner.x - boat.x;
      rideAlone(game, boat);

      expect(boat.x).toBeGreaterThanOrEqual(boat.mooring);
      expect(game.partner).toMatchObject({ y: boat.y, state: 'ko' });
      expect(game.partner.x - boat.x).toBeCloseTo(spot, 0);
    },
  );
});
