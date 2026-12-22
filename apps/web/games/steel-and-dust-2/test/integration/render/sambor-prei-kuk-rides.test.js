import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { SAMBOR_PREI_KUK_RIDES as RIDES } from '../../../src/data/backdrops/sambor-prei-kuk-rides.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { runTicks } from '../../support/test-game.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { pngSize } from '../../support/png-size.js';
import { createRecordedRenderer } from '../../support/recorded-view.js';
import { stand } from '../../support/ride-game.js';
import { SAMBOR, clearedZone, zoneOf } from '../../support/sambor-route.js';

const ART = join(import.meta.dirname, '../../../assets/backdrops/sambor-prei-kuk');
const sizeOf = (name) => pngSize(join(ART, `${name}.png`));

const picturesOf = ({ carrier, hole, holeShaft, breaks, opening, shaft }) =>
  [
    ...[carrier.name, carrier.lit, hole, holeShaft, opening?.shaft, opening?.curb],
    ...(breaks?.pieces ?? []).map((piece) => piece.name),
    ...(breaks?.puffs ?? []),
    ...shaft.layers.map((layer) => layer.name),
  ].filter(Boolean);

// the walls behind the heroes: whatever is as wide as the screen and goes at the ride's own pace
const wallsOf = ({ shaft }) =>
  shaft.layers
    .filter(
      ({ name, front, parallax = 1 }) =>
        !front && parallax === 1 && sizeOf(name).width === VIEW_WIDTH,
    )
    .map(({ name, from = 0 }) => ({ from, to: from + sizeOf(name).height }))
    .sort((first, second) => first.from - second.from);

function riding(scene, share) {
  const { game, zone } = clearedZone(zoneOf(scene));
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x + zone.exit.width / 2);
  runTicks(game, Math.round(zone.exit.brace + (zone.exit.ride - zone.exit.brace) * share));

  return game;
}

describe("Sambor Prei Kuk's rides", () => {
  it.each(Object.entries(RIDES))('%s finds every picture it names', (_, ride) => {
    for (const name of picturesOf(ride)) {
      expect(sizeOf(name).width, name).toBeGreaterThan(0);
    }
  });

  it.each(Object.entries(RIDES))('%s has a wall behind the heroes the whole way', (_, ride) => {
    let covered = 0;
    for (const { from, to } of wallsOf(ride)) {
      expect(from).toBeLessThanOrEqual(covered);
      covered = Math.max(covered, to);
    }

    expect(covered).toBeGreaterThanOrEqual(ride.shaft.height);
  });

  it.each(Object.entries(RIDES))('%s breathes its halos on painted flames', (_, ride) => {
    for (const { name, lights } of ride.shaft.layers.filter((layer) => layer.lights)) {
      const wall = readPngAlpha(join(ART, `${name}.png`));
      for (const [x, y] of lights) {
        const [red, green, blue] = wall.rgb(x, y);

        expect(red, `${name} at ${x}, ${y}`).toBeGreaterThan(230);
        expect(green - blue, `${name} at ${x}, ${y}`).toBeGreaterThan(30);
      }
    }
  });

  it('covers the whole hole with the pieces its floor breaks into, none far wider than a hero', () => {
    const { breaks } = RIDES.figFall;
    const { width } = SAMBOR.zones[zoneOf('fig')].exit;
    const spans = breaks.pieces.map(({ name, x }) => [x, x + sizeOf(name).width]);

    expect(spans.length).toBeGreaterThanOrEqual(4);
    expect(spans[0][0]).toBeLessThanOrEqual(8 - width / 2);
    expect(spans.at(-1)[1]).toBeGreaterThanOrEqual(width / 2 - 8);
    spans.slice(1).forEach(([from], i) => {
      expect(from).toBeLessThanOrEqual(spans[i][1]);
    });
    spans.forEach(([from, to]) => {
      expect(to - from).toBeLessThan(32);
    });
  });

  it("goes down through the fig ruin's floor by a hole with no straight side", () => {
    const hole = readPngAlpha(join(ART, `${RIDES.figFall.holeShaft}.png`));
    const columns = [...Array(hole.width).keys()];
    const edges = [...Array(hole.height).keys()].map((y) =>
      columns.findIndex((x) => hole.alpha(x, y) === 255),
    );

    expect(new Set(edges).size).toBeGreaterThan(5);
  });

  // where each well of the Dig comes up through its roof, by the screen's columns as each ride has it
  it.each([
    ['sp-shaft-dig-low', 230],
    ['fall-shaft', 30],
    ['fall-shaft', 314],
  ])("goes on with the day of the Dig's own well over its top, in %s at %i", (name, middle) => {
    const wall = readPngAlpha(join(ART, `${name}.png`));
    const lightAt = (x) =>
      [...Array(24).keys()]
        .map((i) => wall.rgb(x - 8 + (i % 16), wall.height - 1 - i))
        .reduce((sum, rgb) => sum + rgb[0] + rgb[1] + rgb[2], 0);

    expect(lightAt(middle)).toBeGreaterThan(lightAt(180 - (name === 'fall-shaft' ? 0 : 100)) * 1.3);
  });

  // the Gallery's back wall stands on its floor, row 184, and the hoist's own goes on from its top
  it("goes on up from the Gallery's own wall without a joint", () => {
    const [wall] = SAMBOR.zones[zoneOf('gallery')].tiles.backs;
    const [low, next] = RIDES.brickHoist.shaft.layers;

    expect(low.name).toBe(wall.texture);
    expect(low.from).toBe(-wall.bottom);
    expect(low.from + sizeOf(low.name).height).toBe(next.from);
  });

  it('shows the lions asleep at the top as the hoist comes up to them', () => {
    const render = createRecordedRenderer();
    const game = riding('gallery', 0.9);
    const met = render(game);
    const alone = { ...game, fighters: game.fighters.filter(({ side }) => side === 'player') };

    expect(game.stage.exit.phase).toBe('ride');
    expect(game.fighters.length).toBeGreaterThan(alone.fighters.length);
    expect(render(alone).calls).toBeLessThan(met.calls);
  });
});
