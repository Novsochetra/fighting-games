import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { BOAT_KINDS, breakOf, wreckOf } from '../../../src/data/boats.js';
import { GALLOP_BOATS } from '../../../src/data/gallop-boats.js';
import { FIELDS } from '../../../src/data/gallop-fields.js';
import { EGRETS, SANDBAR } from '../../../src/data/gallop-passers.js';
import { PERCHES } from '../../../src/data/gallop-people.js';
import { GALLOP_BEATS, GALLOP_STRIDE, STRANDED } from '../../../src/data/gallop-run.js';
import { GALLOP_SPRITES } from '../../../src/data/gallop-sprites.js';
import { NEAK_PEAN as ART } from '../../../src/data/backdrops/neak-pean.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { GALLOP, NEAK_PEAN } from '../../support/gallop-game.js';

const zone = NEAK_PEAN.zones[GALLOP];
const BOATS = join(import.meta.dirname, '../../../assets/sprites/boats');
const pictureOf = ({ file }) => readPngAlpha(join(BOATS, file));

describe('the beats of the Gallop', () => {
  it('go on over the lake, a wave to each that waits for one, the last to the far bank', () => {
    const reached = GALLOP_BEATS.map(({ to }) => to);

    expect(reached).toEqual([...reached].sort((first, second) => first - second));
    expect(reached[reached.length - 1]).toBe(Infinity);
    expect(GALLOP_BEATS.filter(({ wave }) => wave !== undefined).map(({ wave }) => wave)).toEqual(
      zone.waves.map((_, i) => i),
    );
  });

  it('call each wave as the raft comes up to where it holds for it', () => {
    const [lake] = NEAK_PEAN.terrain.water.filter((span) => span.lake);
    zone.waves.forEach((wave, i) => {
      const { to } = GALLOP_BEATS.find((beat) => beat.wave === i);

      expect(wave.at).toBeGreaterThan(zone.left);
      expect(wave.at).toBeLessThanOrEqual(lake.from + to);
    });
  });

  it('each have a field to go through, drawn from dressing the road has', () => {
    for (const { field } of GALLOP_BEATS) {
      expect(FIELDS).toHaveProperty(field);
    }

    const names = [
      ...Object.values(FIELDS).flat().filter(Boolean),
      ...Object.values(PERCHES).flatMap(({ under = [], over = [] }) => [...under, ...over]),
    ].map(([name]) => name);
    names.forEach((name) => expect(ART.dress, name).toHaveProperty(name));
  });

  it('pass by stranded people, on perches of their own', () => {
    for (const { beat, who } of STRANDED) {
      expect(GALLOP_BEATS[beat], who).toBeDefined();
      expect(PERCHES).toHaveProperty(who);
    }
  });
});

describe('the boats of the Gallop', () => {
  it('leave a raft wide enough for two heroes and four raiders to fight on', () => {
    expect(GALLOP_BOATS.npRaft.width).toBeGreaterThanOrEqual(176);
  });

  it('are pictures whose deck is a whole row where it says', () => {
    for (const [name, kind] of Object.entries(GALLOP_BOATS)) {
      const { density } = kind;
      const { width, alpha } = pictureOf(kind);
      const isWhole = !/(Break|Wreck)$/.test(name);

      expect(width / density, name).toBeGreaterThanOrEqual(kind.deckLeft + kind.width);
      for (let along = 4; isWhole && along < kind.width - 4; along += 8) {
        const [x, y] = [(kind.deckLeft + along) * density, (kind.topY + 1) * density];
        expect(alpha(x, y), `${name} at ${along}`).toBeGreaterThan(200);
      }
    }
  });

  it('have a broken back and a wreck for each raft of the raiders', () => {
    for (const kind of zone.raiderBoat) {
      expect(BOAT_KINDS).toHaveProperty(breakOf(kind));
      expect(BOAT_KINDS).toHaveProperty(wreckOf(kind));
    }
  });

  it('have the thatch one stands on where its pole is painted, and nothing over it', () => {
    const { npRaft } = GALLOP_BOATS;
    const { alpha } = pictureOf(npRaft);
    const [[left, width, rise]] = npRaft.roofs;
    const row = (npRaft.topY - rise) * npRaft.density;

    for (let along = 0; along < width; along += 2) {
      const x = (npRaft.deckLeft + left + along) * npRaft.density;
      expect(alpha(x, row + 2), `pole at ${along}`).toBeGreaterThan(200);
    }

    expect(row).toBeLessThan(6);
  });
});

describe('the pictures of the Gallop', () => {
  it('have every frame a stride, a pose or a wing beat asks for', () => {
    const { npHorse, npEgrets } = GALLOP_SPRITES;

    expect(npHorse.frames).toBe(GALLOP_STRIDE.frames);
    expect(Object.keys(GALLOP_STRIDE.strikes).every((frame) => frame < npHorse.frames)).toBe(true);
    expect(npEgrets.frames).toBe(GALLOP_SPRITES.npEgretsFar.frames);
  });

  it('stand every egret on the sandbar', () => {
    EGRETS.birds.forEach(([along]) => expect(along).toBeLessThan(SANDBAR.width));
  });
});

describe('the two banks of the Gallop', () => {
  it('have no crate where Balaha rears at the jetty or kneels at the far end', () => {
    const [lake] = NEAK_PEAN.terrain.water.filter((span) => span.lake);
    const inPicture = NEAK_PEAN.crates.filter(({ x }) => x > lake.from - 300 && x < lake.to + 420);

    expect(inPicture).toEqual([]);
  });
});
