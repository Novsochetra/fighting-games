import { AIRCRAFT_SKINS } from '../art/aircraft.js';
import { WORLD_ART } from '../art/worlds/index.js';
import { AIRCRAFT } from '../data/aircraft.js';
import { createEffects } from '../effects/effects.js';
import { createView, eyeInTile } from '../engine/view.js';
import { clamp } from '../lib/scalar.js';
import { scale } from '../lib/vectors.js';
import { velocityOf } from '../sim/jet.js';
import { driftAt, mistAt } from './air.js';
import { listModels, writeShadows } from './models.js';

const LOOKS = AIRCRAFT.map(({ id }) => AIRCRAFT_SKINS[id] ?? AIRCRAFT_SKINS.hanuman);
const CLEAR = new Float32Array(4);

const streaksFor = ({ jet }) => ({
  crowd: clamp((jet.speed - 150) / 230, 0.12, 1),
  flow: scale(velocityOf(jet), 0.008 + jet.burner * 0.012),
});

export class Session {
  constructor({ world, match, you }) {
    Object.assign(this, { world, match, you });
    this.effects = createEffects(match.terrain);
    this.view = createView(world.id);
    this.sky = {
      tops: world.clouds.tops,
      base: WORLD_ART[world.id].look.numbers.cloudBase,
    };
  }

  update(seconds, command) {
    this.match.step(seconds, command);
    const events = this.match.drain();
    events.forEach((event) => this.effects.react(event));
    this.effects.update(this.match, this.you, seconds);

    return events;
  }

  viewFor({ pose, lens, inside = 0, edge = CLEAR, reflect = true, reveal = 2 }) {
    const { match, you, view } = this;
    const { eye, axes } = pose;
    const { time } = match;
    const drift = driftAt(time);
    writeShadows(view.shadows, match.seats, eye);

    return Object.assign(view, {
      ...listModels({ match, eye, you, inside, time, looks: LOOKS }),
      ...this.effects.write(eye, match.tracers),
      axes,
      lens,
      eye,
      eyeInTile: eyeInTile(eye),
      time,
      drift,
      mist: mistAt(this.sky, eye, drift),
      motes: streaksFor(you),
      edge,
      reflect,
      reveal,
    });
  }
}
