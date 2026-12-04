import { describe, expect, it } from 'vitest';
import { drawBolting } from '../../../../src/render/tiles/tile-bolting.js';

const art = { image: { width: 20 } };
const piece = () => ({ art, left: 100, top: 150 });
const lookAt = (tick, heroX) => ({ tick, fighters: [{ side: 'player', x: heroX }] });

function lefts(monkey, look) {
  const drawn = [];
  const context = {
    save() {},

    restore() {},

    drawImage: (image, x) => drawn.push(x),
  };
  drawBolting(context, { piece: monkey, look });

  return drawn;
}

describe('a creature set about the road', () => {
  it('sits still until a hero comes near, then runs off away from them and is not seen again', () => {
    const monkey = piece();

    expect(lefts(monkey, lookAt(10, 400))).toEqual([100]);

    lefts(monkey, lookAt(20, 80));
    const running = lefts(monkey, lookAt(30, 400));

    expect(running[0]).toBeGreaterThan(100);
    expect(lefts(monkey, lookAt(100, 400))).toEqual([]);
    expect(lefts(monkey, lookAt(200, 110))).toEqual([]);
  });
});
