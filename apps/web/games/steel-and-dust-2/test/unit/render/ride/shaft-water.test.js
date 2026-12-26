import { describe, expect, it } from 'vitest';
import { drawWetLayer, isDry, waterRow } from '../../../../src/render/ride/shaft-water.js';

const piece = (name, height = 10) => ({ ready: true, name, image: { name, width: 10, height } });
// the shaft's head stands at row 40 of the screen, the water at 160
const layout = { scroll: 340, shaftHeight: 300, water: 160, tick: 0 };

function drawn(layer, over = {}) {
  const calls = [];
  const context = {
    save: () => {},
    restore: () => {},
    beginPath: () => {},
    clip: () => {},
    rect: (_x, top, _width, tall) => calls.push(['clip', top, top + tall]),
    drawImage: (image, x, y) => calls.push([image.name, x, y]),
  };
  drawWetLayer(context, { layer, layout: { ...layout, ...over } });

  return calls;
}

describe('the water in a shaft that fills', () => {
  it('climbs the screen from its first line to its last', () => {
    expect(waterRow({ water: { from: 178, to: 146 } }, 0.5)).toBe(162);
    expect(waterRow({}, 0.5)).toBeNull();
    expect(isDry(170, {})).toBe(true);
    expect(isDry(170, { water: 160 })).toBe(false);
  });

  it('cuts a fall off where it meets the water, with white water there while its slot is dry', () => {
    const fall = { wet: 'pours', x: 5, row: 20, picture: piece('fall', 300), frames: [] };
    const foam = { wet: 'lands', x: 1, line: 9, picture: piece('foam'), frames: [] };

    expect(drawn(fall)).toEqual([
      ['clip', 0, 160],
      ['fall', 5, 60],
    ]);
    expect(drawn({ ...foam, row: 20 })).toEqual([['foam', 1, 151]]);
    expect(drawn({ ...foam, row: 130 })).toEqual([]);
  });

  it('goes on under itself where the water lies farther down than its picture', () => {
    const fall = { wet: 'pours', x: 5, row: 20, picture: piece('fall', 40), frames: [] };

    expect(drawn(fall).slice(1)).toEqual([60, 100, 140].map((row) => ['fall', 5, row]));
  });

  it('breaks loose at its own tick, and strikes the water once it is down there', () => {
    const fall = { row: 20, bursts: 10, picture: piece('fall', 300), frames: [] };
    const foam = { ...fall, wet: 'lands', x: 1, line: 9, picture: piece('foam') };
    const footAt = (time) => drawn({ ...fall, wet: 'pours', x: 5 }, { time })[0][2];

    expect(footAt(10)).toBe(60);
    expect(footAt(14)).toBe(96);
    expect(footAt(60)).toBe(160);
    expect(drawn(foam, { time: 14 })).toEqual([]);
    expect(drawn(foam, { time: 60 })).toEqual([['foam', 1, 151]]);
  });

  it('puts a candle out as it closes over it, with a hiss that rises and dies away', () => {
    const frames = [0, 1].map((look) => piece(`hiss-${look}`));
    const flame = { wet: 'burns', x: 5, picture: piece('flame'), frames: [], lights: [] };
    const hiss = { wet: 'hisses', x: 0, line: 6, picture: frames[0], frames };

    expect(drawn({ ...flame, row: 100 })).toEqual([['flame', 5, 140]]);
    expect(drawn({ ...hiss, row: 100 })).toEqual([]);
    expect(drawn({ ...flame, row: 116 })).toEqual([]);
    expect(drawn({ ...hiss, row: 116 })).toEqual([['hiss-0', 0, 154]]);
    expect(drawn({ ...hiss, row: 126 })).toEqual([['hiss-1', 0, 154]]);
    expect(drawn({ ...hiss, row: 170 })).toEqual([]);
  });

  it('lets a trickle end on a ledge of the wall, its spray gone once the water is over that', () => {
    const trickle = { wet: 'pours', x: 5, row: 20, rows: 40, picture: piece('fall'), frames: [] };
    const spray = { wet: 'burns', x: 1, picture: piece('spray'), frames: [] };

    expect(drawn(trickle)[0]).toEqual(['clip', 0, 100]);
    expect(drawn({ ...trickle, rows: 120 })[0]).toEqual(['clip', 0, 160]);
    expect(drawn({ ...spray, row: 51 })).toEqual([['spray', 1, 91]]);
    expect(drawn({ ...spray, row: 120 })).toEqual([]);
  });
});
