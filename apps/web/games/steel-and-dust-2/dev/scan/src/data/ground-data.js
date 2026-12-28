import { VIEW_HEIGHT } from '../../../../src/config.js';
import { tilePlatforms } from '../../../../src/render/tiles/stretch-pieces.js';
import { sceneSpan } from '../../../../src/render/scene/zone-scenes.js';
import { heightAt, spansOf, walkedStretches } from './columns.js';

const PLAIN = 'ground';

const holds =
  (x) =>
  ({ from, to }) =>
    x >= from && x < to;

const zoneAt = (mission, x) =>
  mission.zones.find((_, index) => holds(x)(sceneSpan(mission, index))) ?? mission.zones.at(-1);

function materialAt({ tiles }, x) {
  return tiles?.materials.findLast(holds(x))?.kit ?? tiles?.kit ?? PLAIN;
}

function rowsAt(mission, x) {
  const { tiles } = zoneAt(mission, x);
  const top = heightAt(mission.terrain, x);
  const hollow = tiles?.hollows.find(holds(x));
  const rows = hollow
    ? [
        [top, hollow.bottom],
        [hollow.floor, VIEW_HEIGHT],
      ]
    : [[top, VIEW_HEIGHT]];

  return rows.filter(([from, to]) => from < to);
}

const blockOf = ({ from, to, top, bottom }, material) => ({
  x: from,
  y: Math.max(0, top),
  width: to - from,
  height: Math.min(bottom, VIEW_HEIGHT) - Math.max(0, top),
  material,
});

function roadBlocks(mission) {
  const lookOf = (x) => ({
    rows: rowsAt(mission, x),
    material: materialAt(zoneAt(mission, x), x),
  });

  return walkedStretches(mission)
    .flatMap((stretch) => spansOf(stretch, lookOf))
    .flatMap(({ from, to, look }) =>
      look.rows.map(([top, bottom]) => blockOf({ from, to, top, bottom }, look.material)),
    );
}

const freeBlocks = ({ zones }) =>
  zones.flatMap(({ tiles }) =>
    (tiles?.blocks ?? [])
      .filter(({ bare }) => !bare)
      .map((block) => blockOf(block, materialAt({ tiles }, block.from))),
  );

const ledges = (mission) =>
  tilePlatforms(mission.terrain, { from: -Infinity, to: Infinity }).map((ledge) =>
    blockOf(ledge, materialAt(zoneAt(mission, ledge.from), ledge.from)),
  );

export const groundData = (mission) =>
  [...roadBlocks(mission), ...freeBlocks(mission), ...ledges(mission)].filter(
    ({ height }) => height > 0,
  );
