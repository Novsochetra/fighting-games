import { randomBetween } from '../../../lib/math.js';
import { hallOf } from '../../context/hall.js';
import { raidersUp } from '../../raiders-up.js';
import { track } from '../nodes.js';
import { bakeCall } from './call-paints.js';

const LEVELS = { bats: 0.06, creak: 0.13, bell: 0.12 };
const SIDE = 0.8;
const FAR = 0.5;

export const createCalls = () => ({ buffers: {}, due: {} });

export function readyCall({ context, weather }, zones) {
  const { buffers } = weather.calls;
  const wanted = zones.flatMap(({ ambience }) => Object.keys(ambience.calls ?? {}));
  const name = wanted.find((each) => !buffers[each]);
  if (name) {
    buffers[name] = bakeCall(context, name);
  }

  return Boolean(name);
}

export function callsNow({ calls }, { game, every, now }) {
  if (!every) {
    return [];
  }

  const due = Object.keys(every).filter((name) => {
    calls.due[name] ??= now + randomBetween(0.2, 0.8) * every[name];

    return now >= calls.due[name];
  });
  due.forEach((name) => {
    calls.due[name] = now + randomBetween(0.6, 1.4) * every[name];
  });

  return raidersUp(game) ? [] : due.filter((name) => calls.buffers[name]);
}

export function playCall(live, { audio, name, destination, start }) {
  const { context } = live;
  const source = track(live, context.createBufferSource(), { source: true });
  const volume = track(live, context.createGain());
  const far = track(live, context.createGain());

  source.buffer = audio.weather.calls.buffers[name];
  source.playbackRate.value = name === 'bell' ? 1 : randomBetween(0.93, 1.08);
  volume.gain.value = LEVELS[name] * randomBetween(0.6, 1);
  far.gain.value = FAR;

  source.connect(volume);
  volume.connect(far);
  far.connect(hallOf(audio).room);

  if (context.createStereoPanner) {
    const panner = track(live, context.createStereoPanner());
    panner.pan.value = randomBetween(-SIDE, SIDE);
    volume.connect(panner);
    panner.connect(destination);
  } else {
    volume.connect(destination);
  }

  source.start(start);
}
