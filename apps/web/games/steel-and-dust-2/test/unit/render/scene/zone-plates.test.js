import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { drawZonePlates } from '../../../../src/render/scene/zone-plates.js';
import { sceneSpan } from '../../../../src/render/scene/zone-scenes.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const plate = (name) => ({
  ready: true,
  parallax: 0.04,
  image: { width: 800, recordingId: () => `img(${name})` },
});
const MISSION = {
  length: 3000,
  zones: [
    { left: 300, right: 1068, scene: 'yard' },
    { left: 1368, right: 2136, scene: 'roof' },
  ],
};
const zoneScenes = { byName: { yard: { plate: plate('yard') }, roof: { plate: plate('roof') } } };

// the alpha each plate is laid at, with the middle of the screen at `middle`
function platesAt(middle, scenes = zoneScenes) {
  const { context, log } = createRecordingContext(null);
  const painter = { context };
  drawZonePlates(painter, () => {}, {
    mission: MISSION,
    zoneScenes: scenes,
    cameraX: middle - VIEW_WIDTH / 2,
  });

  let alpha = 1;
  const laid = {};
  for (const entry of log) {
    if (entry.startsWith('globalAlpha=')) {
      alpha = Number(entry.slice('globalAlpha='.length));
    } else if (entry.startsWith('drawImage(img(')) {
      laid[entry.slice('drawImage(img('.length, entry.indexOf(')'))] = alpha;
    }
  }

  return laid;
}

describe("the zones' far plates", () => {
  const end = sceneSpan(MISSION, 0).to;

  it("show the zone the screen's middle is in, alone until the last half screen of its stretch", () => {
    expect(platesAt(600)).toEqual({ yard: 1 });
  });

  it("fade the next zone's in over that last half screen", () => {
    expect(platesAt(end - VIEW_WIDTH / 4)).toEqual({ yard: 1, roof: 0.5 });
    expect(platesAt(end + 10)).toEqual({ roof: 1 });
  });

  it("fade the next zone's in between two places of the zone's own where it names them", () => {
    const [{ left }] = MISSION.zones;
    const turning = {
      byName: { ...zoneScenes.byName, yard: { plate: { ...plate('yard'), turnAt: [200, 400] } } },
    };

    expect(platesAt(left + 200, turning)).toEqual({ yard: 1 });
    expect(platesAt(left + 250, turning)).toEqual({ yard: 1, roof: 0.25 });
    expect(platesAt(left + 400, turning)).toEqual({ yard: 1, roof: 1 });
    expect(platesAt(end - VIEW_WIDTH / 4, turning)).toEqual({ yard: 1, roof: 1 });
  });
});

describe("the plates either side of a zone's cut line", () => {
  // the yard's scene stops on the forest giants at offset 700: the line at 1000 on the road
  const cutScenes = {
    byName: { yard: { plate: plate('yard'), cutAt: 700 }, roof: { plate: plate('roof') } },
  };

  // the clip rectangle each plate is drawn inside, with the screen's left at `cameraX`
  function clipsAt(cameraX) {
    const { context, log } = createRecordingContext(null);
    drawZonePlates({ context }, () => {}, { mission: MISSION, zoneScenes: cutScenes, cameraX });

    let clip = null;
    const clips = {};
    for (const entry of log) {
      if (entry.startsWith('rect(')) {
        clip = entry;
      } else if (entry.startsWith('drawImage(img(')) {
        clips[entry.slice('drawImage(img('.length, entry.indexOf(')'))] = clip;
      }
    }

    return clips;
  }

  it('lays each whole, only on its own side of the line, with no fade between', () => {
    expect(clipsAt(800)).toEqual({ yard: 'rect(0,0,200,216)', roof: 'rect(200,0,184,216)' });
  });

  it("lays the next zone's alone once the line is off the screen's left", () => {
    expect(clipsAt(1100)).toEqual({ roof: 'rect(0,0,384,216)' });
  });

  it("cuts on the zone before's line while the screen is in the zone after it", () => {
    expect(clipsAt(1400)).toEqual({ roof: 'rect(0,0,384,216)' });
  });
});

describe('a zone after a cut line, which has none ahead', () => {
  const mission = {
    length: 4000,
    zones: [...MISSION.zones, { left: 2436, right: 3204, scene: 'hill' }],
  };

  // how the hill's plate is laid a quarter screen before the roof's own end, or null
  function hillAlpha(roof) {
    const scenes = {
      byName: {
        yard: { plate: plate('yard'), cutAt: 700 },
        roof: { plate: plate('roof'), ...roof },
        hill: { plate: plate('hill') },
      },
    };
    const { context, log } = createRecordingContext(null);
    const cameraX = sceneSpan(mission, 1).to - (VIEW_WIDTH * 3) / 4;
    drawZonePlates({ context }, () => {}, { mission, zoneScenes: scenes, cameraX });
    const hill = log.findIndex((call) => call.startsWith('drawImage(img(hill)'));

    return hill < 0 ? null : log.slice(0, hill).findLast((call) => call.startsWith('globalAlpha='));
  }

  it("fades the next zone's plate in over its last half screen if it ends on its own", () => {
    expect(hillAlpha({ cutOwnEnd: true })).toBe('globalAlpha=0.5');
  });

  it('keeps its own plate alone to its end if it does not', () => {
    expect(hillAlpha({})).toBeNull();
  });
});

describe("the morning's plate over a zone whose boss is down", () => {
  const morning = { ...plate('morning'), parallax: 0.04 };
  const scenes = {
    byName: {
      yard: { plate: plate('yard') },
      roof: { plate: plate('roof'), daybreak: { plate: morning, fade: 100 } },
    },
  };

  function drawnAt(game, tickCount, looks = scenes) {
    game.tickCount = tickCount;
    const { context, log } = createRecordingContext(null);
    drawZonePlates({ context }, () => {}, {
      mission: MISSION,
      zoneScenes: looks,
      cameraX: 1800,
      game,
    });

    return log;
  }

  function laidAt(game, tickCount) {
    const log = drawnAt(game, tickCount);
    const index = log.findIndex((call) => call.startsWith('drawImage(img(morning)'));

    return index < 0
      ? null
      : Number(
          log
            .slice(0, index)
            .findLast((call) => call.startsWith('globalAlpha='))
            .slice(12),
        );
  }

  it("fades in over the zone's own at the share of the morning come, and not before", () => {
    const game = { lootTime: 0, clearTime: 0 };

    expect(laidAt(game, 0)).toBeNull();

    game.lootTime = 1;
    laidAt(game, 0);

    expect(laidAt(game, 25)).toBeCloseTo(0.25);
  });

  it("is the zone's own where the morning brings none", () => {
    const roof = { plate: plate('roof'), daybreak: { fade: 100 } };
    const noPlate = { byName: { ...scenes.byName, roof } };
    const game = { lootTime: 1, clearTime: 0 };
    drawnAt(game, 0, noPlate);
    const pictures = drawnAt(game, 50, noPlate).filter((call) => call.startsWith('drawImage('));

    expect(pictures.length).toBeGreaterThan(0);
    expect(pictures.every((call) => call.startsWith('drawImage(img(roof)'))).toBe(true);
  });
});

describe('the plates of a zone between two grained lines', () => {
  const zones = [
    { left: 0, right: 1000, scene: 'lake' },
    { left: 1000, right: 2000, scene: 'wall' },
    { left: 2000, right: 3000, scene: 'hall' },
  ];
  const grained = { cutAt: 1000, cutBlend: 100, cutGrain: true };
  const byName = {
    lake: { plate: plate('lake'), ...grained },
    wall: { plate: plate('wall'), ...grained, later: [{ ...plate('dusk'), at: 500, blend: 60 }] },
    hall: { plate: plate('hall') },
  };
  const namesAt = (middle) => {
    const { context, log } = createRecordingContext(null);
    const cameraX = middle - VIEW_WIDTH / 2;
    const scene = { mission: { length: 3000, zones }, zoneScenes: { byName }, cameraX };
    drawZonePlates({ context }, () => {}, scene);

    return ['lake', 'wall', 'dusk', 'hall'].filter((name) =>
      log.some((entry) => entry.startsWith(`drawImage(img(${name})`)),
    );
  };

  it('are those of the nearer line, so the one behind is not wiped off the screen half way', () => {
    expect(namesAt(1050)).toEqual(['lake', 'wall']);
    expect(namesAt(1950)).toContain('hall');
    expect(namesAt(1950)).not.toContain('lake');
  });

  it('are joined by a later one from its own column of the road on', () => {
    expect(namesAt(1200)).not.toContain('dusk');
    expect(namesAt(1400)).toEqual(['wall', 'dusk']);
  });
});

describe('two skies of one shape', () => {
  const zones = [
    { left: 0, right: 1000, scene: 'lake' },
    { left: 1000, right: 2000, scene: 'wall' },
  ];
  const later = [{ ...plate('dusk'), turn: [100, 200] }];
  const byName = {
    lake: { plate: plate('lake'), cutAt: 1000, skyTurn: [400, 600], later },
    wall: { plate: plate('wall') },
  };
  const alphasAt = (cameraX) => {
    const { context, log } = createRecordingContext(null);
    const scene = { mission: { length: 2000, zones }, zoneScenes: { byName }, cameraX };
    drawZonePlates({ context }, () => {}, scene);

    const alphas = log.filter((call, i) => log[i + 1]?.startsWith('drawImage'));

    return alphas.filter((call) => call.startsWith('globalAlpha=')).map((call) => +call.slice(12));
  };

  it('turn into one another over the whole screen as the camera goes, on no line', () => {
    expect(alphasAt(0)).toEqual([1]);
    expect(alphasAt(150)).toEqual([1, 0.5]);
    expect(alphasAt(500)).toEqual([1, 1, 0.5]);
    expect(alphasAt(700)).toEqual([1]);
  });

  it('let the hours of the second one come over it, though the line between them is still near', () => {
    const evening = [{ ...plate('evening'), turn: [100, 300] }];
    byName.wall = { plate: plate('wall'), later: evening };

    expect(alphasAt(1050)).toEqual([1]);
    expect(alphasAt(1200)).toEqual([1, 0.5]);
  });
});
