import { afterEach, describe, expect, it } from 'vitest';
import { BOAT, BOAT_KINDS } from '../../../src/data/boats.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { updateRaiderBoat } from '../../../src/sim/hazards/raider-boats.js';
import { CHASE, createChaseGame, convoyOf } from '../../support/lake-game.js';
import { LAKE_ROAD } from '../../support/lake-road.js';

const CHASE_ZONE = LAKE_ROAD.zones[CHASE];
const boatsOf = (game) => game.boats.filter((boat) => boat.raiders);

function chaseWith(raiderBoat) {
  const { game } = createChaseGame();
  CHASE_ZONE.raiderBoat = raiderBoat;
  // well out on the lake, with open water off both ends of the screen
  const [, , third] = convoyOf(game);
  game.player.x = third.x + 30;
  game.camera.x = third.x - 100;

  return game;
}

const launch = (game, side, count = 1) => {
  for (let i = 0; i < count; i++) {
    launchRaiderBoat(game, { kind: 'grunt', side });
  }
};

const run = (game, boat, ticks) => {
  for (let i = 0; i < ticks && !boat.gone; i++) {
    updateRaiderBoat(game, boat);
  }
};

describe("the raiders' own boats on a lake", () => {
  afterEach(() => {
    delete CHASE_ZONE.raiderBoat;
  });

  it('are the engine boats, one man in each, where the zone names none', () => {
    const { game } = createChaseGame();
    launch(game, 1, 2);

    expect(boatsOf(game).map(({ kind, raiders }) => [kind, raiders.length])).toEqual([
      ['speedboat', 1],
      ['speedboat', 1],
    ]);
  });

  it('are one kind from behind and another from ahead where the zone names two', () => {
    const game = chaseWith(['pdPunt', 'pdLongboat']);
    launch(game, -1);
    launch(game, 1);

    expect(boatsOf(game).map(({ kind, width }) => [kind, width])).toEqual([
      ['pdPunt', BOAT_KINDS.pdPunt.width],
      ['pdLongboat', BOAT_KINDS.pdLongboat.width],
    ]);
  });

  it('differ side by side where a side names more than one, each in its turn', () => {
    const game = chaseWith([['pdRaft', 'pdRaftOpen'], 'pdLongboat']);
    launch(game, -1, 5);
    launch(game, 1);

    expect(boatsOf(game).map(({ kind }) => kind)).toEqual([
      'pdRaft',
      'pdRaftOpen',
      'pdRaft',
      'pdLongboat',
    ]);
  });

  it('take as many men as they have room for before another comes, spread along the deck', () => {
    const game = chaseWith('pdLongboat');
    launch(game, 1, 3);
    const [first, second] = boatsOf(game);
    const [ahead, behind] = first.raiders;

    expect([first.raiders.length, second.raiders.length]).toEqual([2, 1]);
    expect(ahead.x).toBe(first.x + first.width * 0.25);
    expect(behind.x).toBe(first.x + first.width * 0.75);
    expect(first.raiders.every((raider) => raider.aboard === first)).toBe(true);
  });

  it("are the wave's own where it names them, the first man aboard a roofed one up on her roof", () => {
    const game = chaseWith(['pdPunt', 'pdLongboat']);
    for (let i = 0; i < 2; i++) {
      launchRaiderBoat(game, { kind: 'grunt', side: 1, boat: ['pdPunt', 'pdSampan'] });
    }

    const [sampan] = boatsOf(game);
    const [roof] = sampan.roofs;
    const [left, width, rise] = BOAT_KINDS.pdSampan.roofs[0];
    const [up, below] = sampan.raiders;

    // in from ahead she is turned round, her roof with her
    expect(roof.x - sampan.x).toBe(sampan.width - left - width);
    expect([up.y, below.y]).toEqual([sampan.y - rise, sampan.y]);
    expect(game.terrain.platforms).toEqual(expect.arrayContaining([sampan, roof]));

    run(game, sampan, 30);
    expect(up.x).toBeCloseTo(roof.x + roof.width / 2);
  });

  it('go down whole once nobody is left on a poled one, and take her decks from the road at once', () => {
    const game = chaseWith('pdSampan');
    launch(game, 1);
    const [boat] = boatsOf(game);
    game.fighters = game.fighters.filter((fighter) => fighter !== boat.raiders[0]);
    Object.assign(boat, { state: 'docked', wait: BOAT.emptyWait });
    run(game, boat, 2);
    expect(boat.state).toBe('foundering');
    expect(game.terrain.platforms).not.toContain(boat);
    expect(game.terrain.platforms).not.toContain(boat.roofs[0]);

    run(game, boat, 30);
    expect(boat.tilt).toBe(1);
    expect(boat.gone).toBe(false);

    run(game, boat, 20);
    expect(boat.gone).toBe(true);
    expect(boat.sink).toBeGreaterThan(boat.y - boat.roofs[0].y);
  });

  it('are poled away in sight, no deck for anybody any more, where their kind is seen off', () => {
    const game = chaseWith('bmDugout');
    launch(game, 1);
    const [boat] = boatsOf(game);
    game.fighters = game.fighters.filter((fighter) => fighter !== boat.raiders[0]);
    Object.assign(boat, { state: 'docked', wait: BOAT.emptyWait });
    run(game, boat, 1);
    const { x } = boat;
    expect(boat.state).toBe('sailingOff');

    run(game, boat, 30);
    expect(boat.x).toBeLessThan(x);
    expect(game.terrain.platforms).not.toContain(boat);
  });

  it('stand on the seats of their own boat where it names them', () => {
    const game = chaseWith('npLogRaft');
    launch(game, -1, 2);
    const [raft] = boatsOf(game);
    const along = raft.raiders.map(({ x }) => (x - raft.x) / raft.width);
    const seats = BOAT_KINDS.npLogRaft.seats.map((seat) => (raft.side < 0 ? 1 - seat : seat));

    expect(along[0]).toBeCloseTo(seats[0]);
    expect(along[1]).toBeCloseTo(seats[1]);
  });

  it('take nobody more once they are alongside', () => {
    const game = chaseWith('pdLongboat');
    launch(game, 1);
    boatsOf(game)[0].state = 'docked';
    launch(game, 1);

    expect(boatsOf(game).map((boat) => boat.raiders.length)).toEqual([1, 1]);
  });

  it('close up as the boat between them and the deck goes', () => {
    const game = chaseWith('pdPunt');
    launch(game, 1, 2);
    const [first, second] = boatsOf(game);
    run(game, second, 200);
    const outside = second.x;
    Object.assign(second, { state: 'docked', wait: 0 });

    game.boats.splice(game.boats.indexOf(first), 1);
    updateRaiderBoat(game, second);
    expect(outside - second.x).toBe(BOAT.raceSpeed);

    second.wait = 0;
    run(game, second, 35);
    expect(outside - second.x).toBeCloseTo(second.width);
  });

  it('lie half over the deck they make for, or end on with only their bow over it', () => {
    const over = ['speedboat', 'pdPunt'].map((kind) => {
      const game = chaseWith(kind);
      launch(game, 1);
      const [boat] = boatsOf(game);
      run(game, boat, 200);

      return boat.target.x + boat.target.width - boat.x;
    });

    expect(over).toEqual([BOAT_KINDS.speedboat.width / 2, BOAT_KINDS.pdPunt.bowOver]);
  });

  it('race at the pace of their kind', () => {
    const paces = ['spCanoe', 'speedboat'].map((kind) => {
      const game = chaseWith(kind);
      launch(game, 1);
      const [boat] = boatsOf(game);
      const { x } = boat;
      run(game, boat, 1);

      return x - boat.x;
    });

    expect(paces[0]).toBeCloseTo(BOAT_KINDS.spCanoe.speed);
    expect(paces[1]).toBe(BOAT.raceSpeed);
  });

  it("wait for the last of the wall's soldiers to go home, then leave at a pace of their own", () => {
    const game = chaseWith('bcSoldierBoat');
    launch(game, 1, 2);
    const [boat] = boatsOf(game);
    const [first, last] = boat.raiders;
    Object.assign(boat, { state: 'docked', wait: 0 });

    // both have stepped off her, and one of them is home
    first.removed = true;
    last.x = boat.x - 200;
    run(game, boat, BOAT.emptyWait + 10);
    expect(boat).toMatchObject({ state: 'docked', wait: 0 });

    last.removed = true;
    run(game, boat, BOAT.emptyWait + 1);
    expect(boat.state).toBe('leaving');

    const { x } = boat;
    run(game, boat, 1);
    expect(boat.x - x).toBeCloseTo(BOAT_KINDS.bcSoldierBoat.leaveSpeed);
  });

  it("give each of the wall's soldiers a niche of his own to go home to, which goes where she goes", () => {
    const game = chaseWith('bcSoldierBoat');
    launch(game, 1, 2);
    const [boat] = boatsOf(game);
    const { homes, raiders } = boat;
    const offBow = () => homes.map(({ x }) => x - boat.x);
    const [from, places] = [boat.x, offBow()];

    expect(raiders.map(({ home }) => homes.indexOf(home))).toEqual([0, 1]);

    run(game, boat, 5);
    expect(boat.x).not.toBe(from);
    offBow().forEach((place, i) => expect(place).toBeCloseTo(places[i]));
  });

  it('keep off the landings: a poled boat berths on the water, and leaves over it', () => {
    const game = chaseWith('pdLongboat');
    const lake = game.terrain.water.find((span) => span.lake);
    launch(game, 1);
    const [boat] = boatsOf(game);
    const [lead] = convoyOf(game).slice(-1);
    lead.x = lake.to - lead.width;
    boat.target = lead;
    run(game, boat, 400);
    expect(boat.x + boat.width).toBeLessThanOrEqual(lake.to);

    game.camera.x = lead.x - 200;
    Object.assign(boat, { state: 'leaving', away: undefined });
    const { x } = boat;
    updateRaiderBoat(game, boat);
    expect(boat.x).toBe(x - BOAT.raceSpeed);
  });
});
