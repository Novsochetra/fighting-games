import { describe, expect, it } from 'vitest';
import { drawAirBehind } from '../../../../src/render/scene/layer-air.js';
import { drawZoneScenes } from '../../../../src/render/scene/zone-scenes.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const zone = { left: 1000, right: 2400 };
const mission = { length: 3000, zones: [{ left: 0, right: 700 }, zone] };
const fx = picturesOf({ haze: [40, 10] });
const airBehind = [{ kind: 'loops', loops: [{ frames: ['haze'], period: 8, x: 100, y: 60 }] }];

function drawnBehind(layer, cameraX) {
  const { painter, drawn } = pictureRecorder();
  const look = { mission, cameraX, tick: 0, game: null, zoneScenes: { fx } };
  drawAirBehind(painter.context, { layer, zone, index: 1 }, look);

  return drawn;
}

describe('the air behind a far layer', () => {
  it("is laid by the zone's own columns", () => {
    const [haze] = drawnBehind({ airBehind }, zone.left + 30);

    expect(haze).toMatchObject({ name: 'haze', y: 60, alpha: 1 });
    expect(haze.x).toBe(100 - 30 - 20);
  });

  it("thins out at its zone's ends with a layer that fades, and not for one that gives way within", () => {
    const [atTheDoor] = drawnBehind({ airBehind, fade: true }, 850 - 192 - 1);
    const [within] = drawnBehind({ airBehind, fadeOut: [0, 40] }, zone.left + 60);

    expect(atTheDoor?.alpha ?? 0).toBeLessThan(1);
    expect(within.alpha).toBe(1);
  });

  it('stays in its own zone behind a layer that stands whole outside it', () => {
    const wayOff = [{ ...airBehind[0], loops: [{ frames: ['haze'], x: -850, y: 60 }] }];

    expect(drawnBehind({ airBehind: wayOff, fade: false }, zone.left - 900)).toEqual([]);
  });

  it('stays in its own zone behind a layer that runs up to a hard line further on', () => {
    const cut = { from: -Infinity, to: zone.left + 900 };
    const drawnAt = (cameraX) => {
      const { painter, drawn } = pictureRecorder();
      const everywhere = [
        { ...airBehind[0], loops: [{ frames: ['haze'], parallax: 0, x: 100, y: 60 }] },
      ];
      const layer = { airBehind: everywhere, fade: true };
      const look = { mission, cameraX, tick: 0, game: null, zoneScenes: { fx } };
      drawAirBehind(painter.context, { layer, zone, index: 1, cut }, look);

      return drawn;
    };

    expect(drawnAt(0)).toEqual([]);
    expect(drawnAt(zone.left + 700)[0].alpha).toBe(1);
  });

  it("may be mist, in the colour of the road's air, which thins out at its zone's ends as well", () => {
    const mistAt = (cameraX) => {
      const fills = [];
      const context = {
        globalAlpha: 1,
        fillRect: () => fills.push({ color: context.fillStyle, alpha: context.globalAlpha }),
      };
      const layer = { airBehind: [{ kind: 'mist', y: 140, height: 40 }], fade: true };
      const look = { mission, cameraX, tick: 0, game: null, zoneScenes: { fx } };
      drawAirBehind(context, { layer, zone, index: 1 }, { ...look, colors: { mist: 'pale jade' } });

      return fills;
    };

    const within = mistAt(zone.left + 300);
    const atTheDoor = mistAt(850 - 192 - 60);
    expect(new Set(within.map(({ color }) => color))).toEqual(new Set(['pale jade']));
    expect(atTheDoor.length).toBe(within.length);
    expect(atTheDoor[0].alpha).toBeLessThan(within[0].alpha);
  });

  it('is nothing for a layer that names none', () => {
    expect(drawnBehind({}, zone.left)).toEqual([]);
  });
});

describe('the air behind a layer the road does not show', () => {
  const island = {
    ...{ name: 'isle', parallax: 0.04, ready: true, image: { width: 300, height: 216 } },
    ...{ airBehind, shown: ({ gallop }) => gallop.isle === 0 },
  };
  const byName = { lake: { layers: [island], fronts: [] } };
  const backdrop = { zoneScenes: { byName, fx, halo: { ready: false } } };
  const road = {
    length: 3000,
    zones: [
      { left: 0, right: 700 },
      { ...zone, scene: 'lake' },
    ],
  };

  function drawnWith(isle) {
    const { painter, drawn } = pictureRecorder();
    const game = { tickCount: 0, gallop: { isle } };
    drawZoneScenes(painter, () => {}, { game, backdrop, cameraX: 1100, mission: road }, 'back');

    return drawn;
  }

  it('is drawn all the same, so the lake keeps its light as the island grows', () => {
    const isHaze = ({ name }) => name === 'haze';

    expect(drawnWith(0).filter(isHaze)).toHaveLength(1);
    expect(drawnWith(1).filter(isHaze)).toHaveLength(1);
    expect(drawnWith(1)).toHaveLength(1);
  });
});
