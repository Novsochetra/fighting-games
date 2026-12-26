import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { BALAHA } from '../../../../src/data/gallop-run.js';
import { farHorse } from '../../../../src/render/scene/gallop/far-horse.js';
import { rear } from '../../../../src/sim/gallop/balaha-comes.js';
import { createBalaha, updateBalaha } from '../../../../src/sim/gallop/balaha.js';

const lake = { from: 1000, to: 2400 };

function meeting({ zoneIndex = 1, heroX = 900, mode = 'away', horse = {} } = {}) {
  const sounds = [];
  const player = { x: heroX, y: 184, side: 'player' };
  const gallop = {
    index: 1,
    lake,
    run: { speed: 0 },
    horse: { ...createBalaha(), mode, ...horse },
    prints: [],
    dips: [],
  };
  const game = {
    player,
    fighters: [player],
    camera: { x: heroX - 160 },
    stage: { zoneIndex },
    io: { sfx: (key) => sounds.push(key) },
    settings: {},
  };
  const raft = { x: lake.from, y: 184, width: 192 };

  return { game, gallop, raft, sounds, horse: gallop.horse };
}

function pass({ game, gallop, raft }, ticks) {
  const seen = [];
  for (let i = 0; i < ticks; i++) {
    updateBalaha(game, gallop, raft);
    if (seen[seen.length - 1] !== gallop.horse.mode) {
      seen.push(gallop.horse.mode);
    }
  }

  return seen;
}

describe('the horse Balaha comes', () => {
  it('only once the zone before the lake is won, to the gong', () => {
    const before = meeting({ zoneIndex: 0 });
    pass(before, 300);
    expect(before.horse.mode).toBe('away');

    const called = meeting();
    pass(called, 2);
    expect(called.horse.mode).toBe('far');
    expect(called.sounds).toEqual(['gong']);
  });

  it('not once the road has gone on past his zone', () => {
    const later = meeting({ zoneIndex: 2 });
    pass(later, 300);

    expect(later.horse.mode).toBe('away');
  });

  it('not to a hero who is set down past the lake while he is on his way', () => {
    const sought = meeting({ mode: 'near', heroX: lake.to + 500 });
    pass(sought, 2);

    expect(sought.horse.mode).toBe('gone');
  });

  it('to nobody who takes the road up again past the lake', () => {
    const beyond = meeting({ zoneIndex: 3, heroX: lake.to + 900 });
    pass(beyond, 300);

    expect(beyond.horse.mode).toBe('away');
    expect(beyond.sounds).toEqual([]);
  });

  it('far out first, then over the water, rears, and stands before the raft', () => {
    const called = meeting({ heroX: lake.from + 40 });
    const seen = pass(called, 600);

    expect(seen).toEqual(['far', 'near', 'coming', 'rearing', 'waiting']);
    expect(called.horse).toMatchObject({ facing: 1, y: BALAHA.waterY });
    expect(called.horse.x).toBe(called.raft.x + called.raft.width + called.horse.lead);
  });

  it('back from the side he went off by, after the time it takes to turn, his voice before him', () => {
    const called = meeting({ heroX: lake.from + 40 });
    pass(called, BALAHA.far.ticks);
    expect(farHorse(called.horse).x).toBeGreaterThan(VIEW_WIDTH);
    expect(farHorse({ mode: 'far', clock: 1 }).x).toBeLessThan(0);

    pass(called, BALAHA.turns - 4);
    expect(called.horse.mode).toBe('near');
    expect(called.sounds).toEqual(['gong', 'whinny']);
    expect(called.gallop.prints.length).toBeGreaterThan(0);

    pass(called, 8);
    expect(called.horse).toMatchObject({ mode: 'coming', facing: -1 });
  });

  it('not before the water he rears in is on the screen', () => {
    const away = meeting({ heroX: 300 });
    pass(away, 600);
    expect(away.horse.mode).toBe('near');

    away.game.camera.x = lake.from;
    pass(away, 2);
    expect(away.horse.mode).toBe('coming');
  });

  it('rears up over several drawings and lands with a splash before he turns', () => {
    const called = meeting({ heroX: lake.from + 40, mode: 'rearing', horse: { pose: 'crouch' } });
    const drawn = [];
    for (let i = 0; i < 80 && called.horse.mode === 'rearing'; i++) {
      called.horse.clock++;
      rear(called);
      if (drawn[drawn.length - 1] !== called.horse.pose) {
        drawn.push(called.horse.pose);
      }
    }

    expect(drawn.slice(0, 4)).toEqual(['crouch', 'rise', 'half', 'top']);
    expect(drawn).toContain('blown');
    expect(called.sounds).toEqual(['splash']);
    expect(called.horse).toMatchObject({ mode: 'waiting', facing: 1 });
  });
});

describe('the horse Balaha at the gallop', () => {
  it('draws the rope tight as the raft gains way, and marks the water where his hooves strike', () => {
    const running = meeting({ mode: 'pulling' });
    running.gallop.run.speed = 2;
    pass(running, 120);

    expect(running.horse.lead).toBeGreaterThan(BALAHA.lead.taut - 3);
    expect(running.gallop.prints.some(({ kind }) => kind === 'spray')).toBe(true);
    expect(running.sounds).toContain('hoof');
  });

  it('leaps ashore before the raft is in, and runs on to where he waits', () => {
    const landing = meeting({ mode: 'pulling', heroX: 2250 });
    landing.raft.x = lake.to - 192 - 60;
    landing.gallop.run.speed = 1;
    const seen = pass(landing, 400);

    expect(seen.slice(-3)).toEqual(['ashore', 'landed', 'standing']);
    expect(landing.horse.y).toBe(184);
    expect(landing.horse.x).toBeCloseTo(lake.to + BALAHA.stop, 0);
  });

  it('gathers himself for the leap ashore, holds no frame long, and lands with his weight', () => {
    const landing = meeting({ mode: 'pulling', heroX: 2250 });
    landing.raft.x = lake.to - 192 - 60;
    landing.gallop.run.speed = 1;
    const looks = [];
    while (looks.length < 400 && landing.horse.mode !== 'landed') {
      pass(landing, 1);
      if (landing.horse.mode === 'ashore') {
        looks.push({ look: landing.horse.pose ?? landing.horse.gait, y: landing.horse.y });
      }
    }

    const highest = looks.reduce((top, { y }) => Math.min(top, y), Infinity);
    expect(looks[0].y).toBe(BALAHA.waterY);
    expect(highest).toBeLessThan(184 - 10);
    expect(new Set(looks.map(({ look }) => look)).size).toBeGreaterThan(6);
    for (const { look } of looks) {
      expect(looks.filter((other) => other.look === look).length).toBeLessThan(10);
    }

    const thrown = landing.gallop.prints.map(({ kind }) => kind);
    expect(thrown).toContain('fan');
    expect(thrown).toContain('spray');
    expect(landing.sounds).toContain('splash');
  });
});

describe('the horse Balaha takes his leave', () => {
  const x = lake.to + BALAHA.stop;
  const waiting = (heroX) =>
    meeting({ mode: 'standing', heroX, horse: { x, y: 184, facing: 1, pose: 'stand' } });

  it('kneels to a hero who comes up to him, and goes as he came', () => {
    const met = waiting(x - 60);
    const seen = pass(met, 700);

    expect(seen).toEqual(['standing', 'kneeling', 'rising', 'going', 'farewell', 'gone']);
  });

  it('turns to the way they come from by the front, on the spot', () => {
    const met = waiting(x - 300);
    const turned = [];
    for (let i = 0; i < 30; i++) {
      pass(met, 1);
      const { pose, facing } = met.horse;
      if (turned[turned.length - 1] !== `${pose} ${facing}`) {
        turned.push(`${pose} ${facing}`);
      }

      expect(met.horse).toMatchObject({ x, hop: 0 });
    }

    expect(turned).toEqual(['stand 1', 'front 1', 'front -1', 'round -1', 'stand -1']);
  });

  it('waits as long as nobody comes, and goes when they have run by', () => {
    const left = waiting(x - 300);
    pass(left, 300);
    expect(left.horse.mode).toBe('standing');

    left.game.player.x = x + 200;
    pass(left, 1);
    expect(left.horse.mode).toBe('rising');

    pass(left, 20);
    expect(left.horse.mode).toBe('going');
  });
});
