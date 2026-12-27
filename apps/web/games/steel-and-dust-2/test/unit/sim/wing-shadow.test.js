import { describe, expect, it } from 'vitest';
import { WING_SHADOW } from '../../../src/data/wing-shadow.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { updateWingShadow, wingShadowShare } from '../../../src/sim/stage/wing-shadow.js';
import { MOAT, RIDE_SPEC, convoyBoat, rideGame, useRide } from '../../support/baray-ride.js';

useRide();

function onTheRaft() {
  const { game, boat } = rideGame(MOAT);
  const zone = MISSIONS[game.missionIndex].zones[MOAT];
  zone.wingShadow = { at: zone.left + 276 };

  return { game, boat: convoyBoat(game, MOAT) ?? boat, at: zone.wingShadow.at };
}

function run(game, ticks) {
  const shares = [];
  for (let i = 0; i < ticks; i++) {
    game.tickCount++;
    updateWingShadow(game);
    shares.push(wingShadowShare(game));
  }

  return shares;
}

describe('the shadow that passes over a zone once', () => {
  it('has its place on the road from its offset', () => {
    const zones = RIDE_SPEC.zones.map((zone, i) =>
      i === MOAT ? { ...zone, wingShadow: { at: 276 } } : zone,
    );
    const laid = layoutMission({ ...RIDE_SPEC, zones }, MISSIONS.length).zones;

    expect(laid[MOAT].wingShadow).toEqual({ at: laid[MOAT].left + 276 });
    expect(laid.filter(({ wingShadow }) => wingShadow)).toHaveLength(1);
  });

  it('has the end of its water on the road too, where a zone gives one', () => {
    const zones = RIDE_SPEC.zones.map((zone, i) =>
      i === MOAT ? { ...zone, wingShadow: { at: 276, to: 468 } } : zone,
    );
    const { left, wingShadow } = layoutMission({ ...RIDE_SPEC, zones }, MISSIONS.length).zones[
      MOAT
    ];

    expect(wingShadow).toEqual({ at: left + 276, to: left + 468 });
  });

  it('waits for the lead hero, and then a moment more, and crosses at one pace', () => {
    const { game, at } = onTheRaft();
    game.player.x = at - 1;
    expect(run(game, 40).every((share) => share === null)).toBe(true);

    game.player.x = at;
    const shares = run(game, WING_SHADOW.wait + WING_SHADOW.ticks + 30);
    const passing = shares.filter((share) => share !== null);
    expect(shares.indexOf(0)).toBe(WING_SHADOW.wait);
    expect(passing).toHaveLength(WING_SHADOW.ticks + 1);
    expect(passing.at(-1)).toBe(1);
  });

  it('comes once, whoever goes back and past its place again', () => {
    const { game, at } = onTheRaft();
    game.player.x = at;
    run(game, 200);
    game.player.x = at - 60;
    run(game, 10);
    game.player.x = at;

    expect(run(game, 200).every((share) => share === null)).toBe(true);
  });

  it('does not come for one who is first seen past the water it falls on', () => {
    const { game, at } = onTheRaft();
    MISSIONS[game.missionIndex].zones[MOAT].wingShadow = { at, to: at + 100 };
    game.player.x = at + 101;
    expect(run(game, 200).every((share) => share === null)).toBe(true);

    game.player.x = at + 100;
    expect(run(game, 200).some((share) => share !== null)).toBe(true);
  });

  it('stills the bell of the boat from the moment the birds go until it is well past', () => {
    const { game, boat, at } = onTheRaft();
    game.player.x = at;
    run(game, 1);
    const { wait, ticks, hush } = WING_SHADOW;

    expect(boat.hush.to - boat.hush.from).toBe(wait + ticks + hush);
  });
});
