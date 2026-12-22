import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_HEIGHT } from '../../../src/config.js';
import { PHNOM_DA_RIDE_DRESS, PHNOM_DA_RIDES } from '../../../src/data/backdrops/phnom-da-rides.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import {
  CAVE_EXIT,
  CUT_EXIT,
  TERRACES_EXIT,
} from '../../../src/data/missions/specs/21-phnom-da-exits.js';
import { BRICK_TERRACES } from '../../../src/data/missions/specs/21-phnom-da-terraces.js';
import { pngSize } from '../../support/png-size.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-da/', import.meta.url));
const hasPicture = (name) => existsSync(`${folder}${name}.png`);
const { pdShaftFall, pdHoist, pdScaffoldTop } = PHNOM_DA_RIDES;
const layersOf = (ride, name) => ride.shaft.layers.filter((layer) => layer.name === name);

const picturesOf = ({ carrier, shaft, hole, holeShaft, opening }) => [
  ...['name', 'lit', 'braced', 'rope'].map((key) => carrier[key]),
  ...(carrier.frames ?? []).map(({ name }) => name),
  ...shaft.layers.flatMap(({ name, frames = [] }) => [name, ...frames]),
  hole,
  holeShaft,
  ...Object.values(opening ?? {}),
];

describe("Phnom Da's rides", () => {
  it('have every picture they name, and every piece at their ends', () => {
    const names = Object.values(PHNOM_DA_RIDES).flatMap(picturesOf).filter(Boolean);
    const dress = Object.values(PHNOM_DA_RIDE_DRESS).flatMap(({ file, frames = [] }) => [
      file,
      ...frames,
    ]);

    expect([...names, ...dress].filter((name) => !hasPicture(name))).toEqual([]);
  });

  it('are the ones the zones leave by', () => {
    const exits = [CUT_EXIT, CAVE_EXIT, TERRACES_EXIT];

    expect(exits.map(({ art }) => art)).toEqual(Object.keys(PHNOM_DA_RIDES));
    expect(exits.every(({ standAboard }) => standAboard)).toBe(true);
  });

  it('go across the screen only while neither zone is on it', () => {
    [
      [CUT_EXIT, pdShaftFall],
      [CAVE_EXIT, pdHoist],
    ].forEach(([{ driftOver }, { shaft }]) => {
      const zoneShare = VIEW_HEIGHT / (VIEW_HEIGHT + shaft.height);
      expect(driftOver[0]).toBeGreaterThanOrEqual(zoneShare - 0.005);
      expect(driftOver[1]).toBeLessThanOrEqual(1 - zoneShare + 0.005);
    });
  });
});

describe('the plank cover over the old shaft', () => {
  it('is whole, then wet, then sags, then is gone, its hole behind it', () => {
    const { carrier, hole, holeAlone } = pdShaftFall;

    expect([carrier.name, carrier.lit, carrier.braced]).toEqual([
      'ride/cover',
      'ride/cover-wet',
      'ride/cover-sag',
    ]);
    expect(carrier.frames).toEqual([{ at: 1e-6, name: 'ride/cover-gone' }]);
    expect({ hole, holeAlone }).toEqual({ hole: 'ride/fall-hole', holeAlone: true });
  });
});

describe('the flood under the hoist', () => {
  const travel = VIEW_HEIGHT + pdHoist.shaft.height;
  const lake = layersOf(pdHoist, 'fx/flood-0');
  const silt = layersOf(pdHoist, 'ride/hoist-silt-0');
  const LINE = 8;
  const shownIn = (strips, share) =>
    strips.filter(({ fade }) => share >= fade[0] && share < fade[3] + 1e-9);
  const rowOf = ({ name, from, parallax }, share) =>
    Math.round(share * travel * parallax) - from - pngSize(`${folder}${name}.png`).height + LINE;

  // the row of the screen the water stands at, one for all the strips shown at this share
  function lineAt(share) {
    const rows = [...shownIn(lake, share), ...shownIn(silt, share)].map((strip) =>
      rowOf(strip, share),
    );
    expect(new Set(rows).size, `rows at ${share}`).toBe(1);

    return rows[0];
  }

  it("starts on the cave's own waterline and keeps 24 rows under the deck", () => {
    expect(lineAt(0)).toBe(144);
    [0.06, 0.22, 0.4, 0.49].forEach((share) => {
      expect(lineAt(share)).toBe(CAVE_EXIT.midFloor + 24);
    });
  });

  it('is left behind without a jump', () => {
    [lake[1].fade[1], silt[1].fade[0]].forEach((share) => {
      expect(Math.abs(lineAt(share) - lineAt(share - 0.001))).toBeLessThanOrEqual(2);
    });
    expect(lineAt(0.6)).toBeGreaterThan(VIEW_HEIGHT);
  });

  // the cave's dark lake rose past laterite and brick, which it never lay on
  it('has turned from the lake into the ochre flood before the raiders and the brick', () => {
    const [coming] = silt;
    const whole = coming.fade[1];

    expect(shownIn(silt, 0)).toEqual([]);
    expect(whole).toBeLessThanOrEqual(CAVE_EXIT.fights[0].at);
    lake.forEach(({ fade }) => expect(fade[3]).toBeLessThanOrEqual(whole));
    [whole, 0.3, 0.49, 0.6].forEach((share) => expect(shownIn(silt, share)).toHaveLength(1));
    expect(pdHoist.shaft.layers.indexOf(coming)).toBeGreaterThan(
      pdHoist.shaft.layers.indexOf(lake[1]),
    );
  });

  it('is there for the raiders who come up out of it, and gone for none of them', () => {
    const { fights } = CAVE_EXIT;

    expect(fights.map(({ from }) => from)).toEqual(['water', 'ledge']);
    expect(lineAt(fights[0].at)).toBe(CAVE_EXIT.midFloor + 24);
    fights.forEach(({ kinds }) =>
      kinds.forEach((kind) => expect(ENEMY_TYPES[kind], kind).toBeDefined()),
    );
  });
});

describe('the wall that hides the foot of the zone a lift comes up to', () => {
  const pieces = [
    [pdHoist, 'ride/hoist-bed'],
    [pdHoist, 'ride/hoist-weir-0'],
    [pdScaffoldTop, 'ride/stage-wall'],
    [pdScaffoldTop, 'ride/stage-wing'],
    [pdScaffoldTop, 'ride/stage-kerb'],
    [pdScaffoldTop, 'ride/stage-cloud'],
  ];
  const topOf = ({ shaft }, { name, from, parallax }, share) => {
    const { height } = pngSize(`${folder}${name}.png`);

    return Math.round(share * (VIEW_HEIGHT + shaft.height) * parallax) - from - height;
  };

  it.each(pieces)('is off the screen as it arrives, with no jump on the way: %#', (ride, name) => {
    const [along, faster] = layersOf(ride, name);
    const turn = along.fade[3];

    expect(faster.fade[0]).toBe(turn);
    expect(Math.abs(topOf(ride, along, turn) - topOf(ride, faster, turn))).toBeLessThanOrEqual(1);
    expect(topOf(ride, faster, 1)).toBeGreaterThanOrEqual(VIEW_HEIGHT);
  });

  // the buffalo stood on a dry shelf till the wall was gone
  it('lies under the water of the terraces all the way, so they come up flooded', () => {
    const waterOverFoot = VIEW_HEIGHT - GROUND_Y + BRICK_TERRACES.flood.levels[0];
    const [bed] = layersOf(pdHoist, 'ride/hoist-bed');
    const { height } = pngSize(`${folder}ride/hoist-bed.png`);

    expect(bed.from + height - pdHoist.shaft.height).toBeLessThan(waterOverFoot);
  });

  it('is not laid over the arch the hoist comes up before', () => {
    expect(CAVE_EXIT.opening).toBe(false);
    expect(pdHoist.opening).toBeUndefined();
  });
});

describe('the galleries in the well', () => {
  it('stand level with the deck where the hoist stops for the raiders in them', () => {
    const GALLERY = 444;
    const [, second] = CAVE_EXIT.fights;
    const deck = second.at * (VIEW_HEIGHT + pdHoist.shaft.height) - CAVE_EXIT.midFloor;

    expect(Math.abs(deck - GALLERY)).toBeLessThanOrEqual(2);
  });
});

describe('the stage up the last wall', () => {
  it('rides under the open sky, the zones turning with it', () => {
    expect(pdScaffoldTop).toMatchObject({ openAir: true, carryLayers: true, panned: true });
  });

  it("ends the summit's picture where its flood goes over the wall", () => {
    const [spill] = layersOf(pdScaffoldTop, 'ride/stage-spill-0');
    const { height } = pngSize(`${folder}ride/stage-spill-0.png`);

    expect(spill.from + height).toBe(pdScaffoldTop.shaft.height);
    expect(spill.join).toBe(true);
  });
});
