import { afterEach, describe, expect, it } from 'vitest';
import { createMemory, drive, keepAlive } from '../../../dev/tour/src/autopilot/drive.js';
import { blockAt, blockBox } from '../../../src/sim/hazards/derrick-swing.js';
import { isBroken } from '../../../src/sim/hazards/fences.js';
import { letsRaidersBy } from '../../../src/sim/hazards/hurdle-hold.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { BENG_MEALEA, zoneOf } from '../../support/beng-mealea-route.js';
import { restoreRandom, watch, waveCalled } from '../../support/beng-mealea-waves.js';

const COLUMN = 16;
const FIRST_SECOND = 60;
const TEN_SECONDS = 600;
const LONGEST_FIGHT = 3600;
const REACH = 150;
// where the hero stands as the wave comes: where it starts, or as far on as he may have run, which is never
// past the thorns that shut his way
const RUN_ON = [0, 72, 144];
const BEFORE_THORNS = 16;

const zoneNamed = (scene) => BENG_MEALEA.zones[zoneOf(scene)];
const runTo = (at, on) => {
  const thorns = BENG_MEALEA.fences.map(({ x }) => x - BEFORE_THORNS).filter((x) => x > at);

  return Math.min(at + on, ...thorns);
};

const fought = BENG_MEALEA.zones.filter(({ lake, boss }) => !lake && !boss);
const spots = fought.flatMap((zone) =>
  zone.waves.flatMap(({ at }, wave) =>
    RUN_ON.map((on) => [
      `${zone.label}, wave ${wave + 1}, ${on} on`,
      zone,
      { wave, x: runTo(at, on) },
    ]),
  ),
);

const thornsBetween = ({ fences }, one, other) =>
  fences.some(
    (fence) =>
      !isBroken(fence) && !letsRaidersBy(fence) && (fence.x - one.x) * (fence.x - other.x) < 0,
  );

const drowned = (raiders) =>
  raiders.filter(({ fell }) => fell < FIRST_SECOND).map(({ kind, madeAt }) => `${kind}, ${madeAt}`);

afterEach(restoreRandom);

describe("Beng Mealea's waves", () => {
  it.each(spots)('come in alive and get at the hero: %s', (_, zone, { wave, x }) => {
    const { game } = waveCalled(zone.scene, wave, { x: x - zone.left });
    const raiders = watch(game, TEN_SECONDS);
    // one who ran from her light is gone, and what the block or the balk struck later is theirs
    const there = raiders.filter(({ raider, fell }) => fell === undefined && !raider.removed);
    const lost = there.filter(
      ({ raider, kind }) =>
        Math.abs(raider.x - game.player.x) > REACH ||
        // a Pole Vaulter goes over thorns and back
        (kind !== 'vaulter' && thornsBetween(game, raider, game.player)),
    );

    expect(raiders.length).toBeGreaterThan(1);
    expect(drowned(raiders)).toEqual([]);
    expect(lost.map(({ kind, madeAt }) => `${kind} from ${madeAt - zone.left}`)).toEqual([]);
  });

  // both edges of the screen may lie over a breach there
  it('come in alive wherever the hero is in the gate house', () => {
    const { waves } = zoneNamed('causeway');
    const pad = 4;
    for (let column = 27; column <= 40; column++) {
      const { game } = waveCalled('causeway', 1, { x: pad + column * COLUMN });
      const raiders = watch(game, waves[1].kinds.length * 28 + FIRST_SECOND);

      expect(raiders, `column ${column}`).toHaveLength(waves[1].kinds.length);
      expect(drowned(raiders), `column ${column}`).toEqual([]);
    }
  });

  it("send the first Pole Vaulter over the breach behind him, from the hero's own way in", () => {
    const { game, zone } = waveCalled('causeway', 1, { x: 4 + 33 * COLUMN });
    const [vaulter, ...others] = watch(game, 240);
    const [breach] = game.terrain.water;

    expect(vaulter.kind).toBe('vaulter');
    expect(vaulter.madeAt).toBeLessThan(breach.from);
    expect(vaulter.raider.x).toBeGreaterThan(breach.to);
    expect(breach.from).toBeGreaterThan(zone.left);
    expect(others.map(({ madeAt }) => madeAt > game.player.x)).toEqual([true, true]);
  });
});

describe("the derrick's block in the Rubble Field", () => {
  const field = zoneNamed('field');
  const last = field.waves.length - 1;

  it('leaves the last wave to the hero: one who only stands there does not win it', () => {
    for (const on of [-112, -64, -32, 0, 24]) {
      const x = field.waves[last].at - field.left + on;
      const { game } = waveCalled('field', last, { x });
      const raiders = watch(game, TEN_SECONDS * 2);

      expect(raiders.length).toBeGreaterThanOrEqual(4);
      expect(raiders.filter(({ fell }) => fell !== undefined).length, `at ${x}`).toBeLessThan(2);
    }
  });

  // whoever it strikes has it at him as his health goes
  function strikes(game, before) {
    const area = blockBox(blockAt(game.derricks[0]));
    const isUnder = ({ x }) => Math.abs(x - area.x - area.width / 2) < area.width;

    return game.derricks[0].struck.filter((one) => one.hp < before.get(one) && isUnder(one));
  }

  // the raiders of the last two waves as they fall to a hero who fights, each with what beat him
  function fallen(seed) {
    const x = field.waves[last - 1].at - field.left;
    const { game } = waveCalled('field', last - 1, { x, seed });
    const memory = createMemory();
    const beaten = new Map();
    for (let i = 0; i < LONGEST_FIGHT && game.stage.zoneIndex === zoneOf('field'); i++) {
      const before = new Map(game.fighters.map((one) => [one, one.hp]));
      keepAlive(game);
      drive(game, memory, { quickFights: false });
      tick(game);

      const struck = strikes(game, before);
      game.fighters
        .filter((one) => one.side === 'enemy' && one.state === 'ko' && !beaten.has(one))
        .forEach((one) => beaten.set(one, struck.includes(one) ? 'block' : 'hero'));
    }

    return [...beaten.values()];
  }

  it('beats fewer than a third of the raiders of a hero who fights', () => {
    const beaten = [1, 2, 3, 4].flatMap(fallen);

    expect(beaten.length).toBeGreaterThan(20);
    expect(beaten.filter((by) => by === 'block').length).toBeLessThan(beaten.length / 3);
  });

  it('swings over the way to the last fight, on level ground', () => {
    const [{ x, reach }] = BENG_MEALEA.derricks;
    const floor = groundAt(BENG_MEALEA.terrain, x);

    expect(x + reach).toBeLessThan(field.waves[last].at);
    for (let along = x - reach; along <= x + reach; along += 8) {
      expect(groundAt(BENG_MEALEA.terrain, along)).toBe(floor);
    }
  });
});
