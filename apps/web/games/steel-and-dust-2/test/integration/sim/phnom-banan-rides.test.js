import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { RIDE_CUES } from '../../../src/data/phnom-banan-ride-cues.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startCoop } from '../../../src/sim/coop/partner.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame } from '../../support/test-game.js';

const missionIndex = MISSIONS.findIndex((mission) => mission.theme === 'phnomBanan');
const mission = MISSIONS[missionIndex];
// the longest that raiders coming aboard hold a ride up
const ABOARD = 600;
const RIDES = [
  ['pbFall', 'the fall into the Bats’ Deep'],
  ['pbHoist', 'the hoist up to the five towers'],
];

function boarded(art, partner) {
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, missionIndex);
  startPlay(game);
  game.gateRun = null;

  const index = mission.zones.findIndex((zone) => zone.exit?.art === art);
  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));

  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  heroesOf(game).forEach((hero, i) =>
    stand(game, hero, zone.exit.x + zone.exit.width / 2 - i * 20),
  );

  return { game, zone, index };
}

// stays aboard to the ride's end; whoever comes over the side is knocked off at once
function rideOut({ game, zone }) {
  const seen = new Set();
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  let ticks = 0;
  for (; ticks < longest && (ticks === 0 || game.stage.exit); ticks++) {
    tick(game);
    game.fighters
      .filter((fighter) => fighter.side !== 'player')
      .forEach(({ kind }) => seen.add(kind));
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  }

  return { seen: [...seen].sort(), ticks };
}

describe.each(RIDES)('Phnom Banan, %s: %s', (art) => {
  it.each([
    ['one hero', null],
    ['two heroes', 'ember'],
  ])('lands %s on level ground, unhurt', (_, partner) => {
    const aboard = boarded(art, partner);
    const { game, zone, index } = aboard;
    const health = heroesOf(game).map((hero) => hero.hp);

    rideOut(aboard);

    const heroes = heroesOf(game);
    expect(game.stage.exit).toBeNull();
    expect(game.stage.zoneIndex).toBe(index + 1);
    expect(heroes).toHaveLength(partner ? 2 : 1);
    expect(heroes.map((hero) => hero.hp)).toEqual(health);

    const left = zone.exit.x + zone.exit.shift;
    expect(new Set(heroes.map((hero) => floorAt(game.terrain, hero.x))).size).toBe(1);
    for (const hero of heroes) {
      expect(hero.y).toBe(floorAt(game.terrain, hero.x));
      expect(hero.airborne).toBe(false);
      expect(hero.x).toBeGreaterThanOrEqual(left);
      expect(hero.x).toBeLessThanOrEqual(left + zone.exit.width);
    }
  });
});

describe('Phnom Banan, how its rides go', () => {
  it('drops him for two to four seconds, with nobody to fight on the way', () => {
    const { seen, ticks } = rideOut(boarded('pbFall', null));

    expect(seen).toEqual([]);
    expect(ticks).toBeGreaterThan(120);
    expect(ticks).toBeLessThan(240);
  });

  it('brings a hanger and a scrapper aboard the hoist at its one stop', () => {
    expect(rideOut(boarded('pbHoist', null)).seen).toEqual(['hanger', 'scrapper']);
  });

  it.each(RIDES)('sounds %s by its own ticks, each cue no more often than it is written', (art) => {
    const aboard = boarded(art, null);
    const heard = [];
    aboard.game.io.sfx = (sound) => heard.push(sound);

    rideOut(aboard);

    // the hoist stands at its stop for the raiders, and no cue comes again while it does
    const own = new Set(RIDE_CUES[art].map(({ sound }) => sound));
    for (const sound of own) {
      const written = RIDE_CUES[art].filter((cue) => cue.sound === sound);
      const most = written.reduce((sum, { every }) => sum + (every ? 1 / every : 1), 0);
      const times = heard.filter((each) => each === sound).length;
      expect(times, sound).toBeGreaterThan(0);
      expect(times, sound).toBeLessThanOrEqual(Math.round(most));
    }
  });
});
