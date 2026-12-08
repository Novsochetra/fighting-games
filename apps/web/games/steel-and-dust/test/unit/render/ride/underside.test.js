import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawArrivingUnderside } from '../../../../src/render/ride/underside.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const kit = { recordingId: () => 'kit' };
const scene = { theme: 'none', game: { terrain: { water: [{ from: 0, to: 96 }] } } };
const art = { openAir: true, underside: true };

function cellsDrawn({ offsetY, direction = 1, own = art }) {
  const { context, log } = createRecordingContext(null);
  const zone = { cameraX: 0, offsetY, kit };
  drawArrivingUnderside(createPainter(context), { art: own, scene, direction, zone });

  return log.filter((call) => call.startsWith('drawImage(kit'));
}

describe("the underside of the zone ahead coming down on a lift's ride", () => {
  it('lays the kit under the cut wherever the zone has ground, never over its open air', () => {
    const cells = cellsDrawn({ offsetY: -120 });
    const lefts = cells.map((call) => Number(call.split(',')[5]));

    expect(cells.length).toBeGreaterThan(0);
    expect(lefts.every((x) => x >= 96)).toBe(true);
    expect(cells.some((call) => call.endsWith(',96,16,16)'))).toBe(true);
  });

  it('draws nothing once the cut is off the screen, on a fall, or without asking', () => {
    expect(cellsDrawn({ offsetY: 0 })).toEqual([]);
    expect(cellsDrawn({ offsetY: -120, direction: -1 })).toEqual([]);
    expect(cellsDrawn({ offsetY: -120, own: { openAir: true } })).toEqual([]);
  });

  function shadesDrawn(own) {
    const { context, log } = createRecordingContext(null);
    const zone = { cameraX: 0, offsetY: -120, kit };
    drawArrivingUnderside(createPainter(context), { art: own, scene, direction: 1, zone });

    return log.filter((call) => call.startsWith('fillRect('));
  }

  it('lays its shade in one band across the screen', () => {
    expect(shadesDrawn(art)).toEqual(['fillRect(0,96,384,6)']);
  });

  it('lays its shade under the ground only when the ride asks, never across the open air', () => {
    const shades = shadesDrawn({ ...art, shadeUnderGround: true });

    expect(shades.length).toBeGreaterThan(1);
    expect(shades.every((call) => Number(call.slice(9).split(',')[0]) >= 96)).toBe(true);
  });
});
