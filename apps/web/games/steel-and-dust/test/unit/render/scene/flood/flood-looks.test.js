import { describe, expect, it } from 'vitest';
import { FLOOD_LOOKS } from '../../../../../src/art/flood-colors.js';
import { coatsOn, lookAt } from '../../../../../src/render/scene/flood/flood-looks.js';
import { floodArt } from '../../../../support/flood-art.js';
import { standingFlood } from '../../../../support/flood-game.js';

const SCREEN = 384;
const JOIN = 1000;
const HALF = 160;

const canal = standingFlood(0, { to: JOIN, joined: { before: false, after: true } });
const village = standingFlood(0, {
  zone: 1,
  from: JOIN,
  look: 'village',
  joined: { before: true, after: false },
});
const FLOODS = [canal, village];

function coatsAt(cameraX, { floods = FLOODS, art = floodArt() } = {}) {
  const run = { flood: floods[0], from: cameraX, to: cameraX + SCREEN, row: 184, lift: 3, fall: 0 };

  return coatsOn(art, floods, [run]);
}

const under = (x, { from, to }) => x >= from && x < to;
// how much each coat hides of the one under it at a column of the road
const wornAt = (coats, x) =>
  coats.flatMap(({ image, pieces }) =>
    pieces.filter((piece) => under(x, piece)).map(({ share }) => [image.name, share]),
  );
// and how strong what is its own alone is there
const ownAt = (coats, x) =>
  coats.flatMap(({ own }) =>
    own.filter((piece) => under(x, piece)).map(({ share, left }) => share * left),
  );

describe('the look of the water', () => {
  it("is its zone's own, with the colours that go with it", () => {
    const [coat, ...others] = coatsAt(100);

    expect(others).toEqual([]);
    expect(coat).toMatchObject({ image: { name: 'water-canal' }, deep: FLOOD_LOOKS.canal.deep });
    expect(coat.pieces).toMatchObject([{ from: 100, to: 100 + SCREEN, share: 1 }]);
    expect(coatsAt(JOIN + HALF).map(({ image }) => image.name)).toEqual(['water-village']);
  });

  it('turns into the next one along the road, half way on the line between the two', () => {
    const coats = coatsAt(JOIN - SCREEN / 2);
    const villageShares = coats[1].pieces.map(({ share }) => share);

    expect(villageShares.toSorted((one, other) => one - other)).toEqual(villageShares);
    expect(wornAt(coats, JOIN - 1)[1][1]).toBeCloseTo(0.5, 1);
    expect(wornAt(coats, JOIN - HALF - 1)).toEqual([['water-canal', 1]]);
    expect(Math.max(...villageShares.map((share, i) => share - (villageShares[i - 1] ?? 0)))).toBe(
      1 / 16,
    );
  });

  // the village's water turned brown under his eyes as the camera caught up with him
  it('is the same at a place on the road wherever the camera stands', () => {
    const cameras = [JOIN - 300, JOIN - 200, JOIN - 120];

    [JOIN - 80, JOIN + 10, JOIN + 70].forEach((x) => {
      const seen = cameras.map((cameraX) => wornAt(coatsAt(cameraX), x));
      expect(seen[1]).toEqual(seen[0]);
      expect(seen[2]).toEqual(seen[0]);
    });
  });

  it('takes what is its own alone with it as it goes', () => {
    const coats = coatsAt(JOIN - SCREEN / 2);
    const [canals, villages] = ownAt(coats, JOIN + 90);

    expect(canals).toBeLessThan(0.3);
    expect(canals + villages).toBeCloseTo(1);
  });

  it('stays what it is up to a cut in the road', () => {
    const floods = FLOODS.map((flood) => ({ ...flood, joined: { before: false, after: false } }));
    const coats = coatsAt(JOIN - SCREEN / 2, { floods });

    expect(wornAt(coats, JOIN - 1)).toEqual([['water-canal', 1]]);
    expect(wornAt(coats, JOIN)).toEqual([['water-village', 1]]);
  });

  it('is nothing until its sheet has come', () => {
    const art = floodArt();
    art.looks.canal.ready = false;

    expect(coatsAt(100, { art })).toEqual([]);
    expect(coatsAt(100, { art: floodArt(['village']) })).toEqual([]);
    expect(lookAt(art, FLOODS, 100)).toBeNull();
    expect(lookAt(art, [], 100)).toBeNull();
  });
});

describe('what is stamped on the water', () => {
  it('is of the look it wears most there', () => {
    const nameAt = (x) => lookAt(floodArt(), FLOODS, x).image.name;

    expect(nameAt(JOIN - 40)).toBe('water-canal');
    expect(nameAt(JOIN + 40)).toBe('water-village');
  });

  it('mirrors as much as its colours do there', () => {
    const mirrorAt = (x) => lookAt(floodArt(), FLOODS, x).mirror;
    const [from, to] = [FLOOD_LOOKS.canal.mirror, FLOOD_LOOKS.village.mirror];

    expect(mirrorAt(JOIN - HALF)).toBe(from);
    expect(mirrorAt(JOIN)).toBeCloseTo((from + to) / 2);
    expect(mirrorAt(JOIN + HALF)).toBeCloseTo(to);
  });
});
