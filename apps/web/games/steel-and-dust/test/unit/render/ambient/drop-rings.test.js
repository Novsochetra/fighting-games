import { describe, expect, it } from 'vitest';
import { dropsOn } from '../../../../src/render/scene/ambient/drop-rings.js';

const effect = { count: 40, rows: [181, 194], parallax: [0.5, 1], comesOn: [100, 300] };
const at = (tick, cameraX = 300) => dropsOn(effect, { tick, cameraX });
const mean = (list) => list.reduce((sum, value) => sum + value, 0) / list.length;

describe('drops ringing on open water', () => {
  it('come on as the heroes go into the rain', () => {
    expect([0, 200, 300].map((cameraX) => at(7, cameraX).length)).toEqual([0, 20, 40]);
  });

  it('fall over all the rows of it, the more and the smaller the further off', () => {
    const drops = [0, 40, 80, 120].flatMap((tick) => at(tick));
    const rows = drops.map(({ row }) => row);
    const sizeAt = (test) => mean(drops.filter(({ row }) => test(row)).map(({ size }) => size));

    expect([Math.min(...rows), Math.max(...rows)]).toEqual([181, 194]);
    expect(mean(rows)).toBeLessThan(187);
    expect(sizeAt((row) => row < 184)).toBeLessThan(sizeAt((row) => row > 191));
  });

  it('open on their spot for a few ticks, then fall somewhere else', () => {
    const [first] = at(0);
    const [later] = at(15);
    const [next] = at(16);

    expect([later.x, later.row]).toEqual([first.x, first.row]);
    expect([first.beat, later.beat]).toEqual([0, 3]);
    expect([next.x, next.row]).not.toEqual([first.x, first.row]);
  });

  it('lie on the water as the camera goes by', () => {
    const clearOfTheEdge = at(0).filter(({ x }) => x > 40);
    const rows = clearOfTheEdge.map(({ row }) => row);
    const slotOn = (wanted) => at(0).findIndex(({ row, x }) => row === wanted && x > 40);
    const [near, far] = [slotOn(Math.max(...rows)), slotOn(Math.min(...rows))];
    const slip = (slot) => at(0)[slot].x - at(0, 320)[slot].x;

    expect(slip(near)).toBeGreaterThan(slip(far));
    expect(slip(far)).toBeGreaterThanOrEqual(10);
  });
});
