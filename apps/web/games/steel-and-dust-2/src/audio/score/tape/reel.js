import { Howl } from '../../../../../../packages/howler/src/vendor/howler.js';
import { letGoWhenEnded } from './let-go.js';

// long enough not to click, short enough to keep the first beat whole
const START_MS = 30;
const RISE_MS = 220;
const FALL_MS = 1800;
const LEAVE_MS = 900;

// the layers of one song: an `id` is the sound a layer is heard as, null once it is still
export const createReel = (source) => ({
  source,
  on: false,
  layers: Object.entries(source.layers).map(([file, loud]) => ({
    howl: new Howl({ src: [file], sprite: { loop: [...source.loop, true] }, volume: 0 }),
    loud,
    level: 0,
    id: null,
  })),
});

export const isReady = ({ layers }) => layers.every(({ howl }) => howl.state() === 'loaded');

export const isStill = ({ on, layers }) => !on && layers.every(({ id }) => id === null);

// Howler never ends a fade that has nowhere to go
function glide({ howl, id }, { level, time }) {
  const from = howl.volume(id);
  if (from !== level) {
    howl.fade(from, level, time, id);
  }

  return from !== level;
}

function setLevel(layer, { level, time }) {
  if (layer.level !== level) {
    glide(layer, { level, time });
    layer.level = level;
  }
}

// every layer starts in one go, the silent ones too, so they stay together for as long as they run
export function startReel(reel, heat) {
  reel.on = true;
  reel.layers.forEach((layer) => {
    layer.id = layer.howl.play('loop');
  });
  reel.layers.forEach((layer) => setLevel(layer, { level: layer.loud[heat], time: START_MS }));
}

export function steerReel(reel, heat) {
  reel.layers.forEach((layer) => {
    const level = layer.loud[heat];
    setLevel(layer, { level, time: level > layer.level ? RISE_MS : FALL_MS });
  });
}

function leave(layer) {
  const { howl, id } = layer;
  const rest = () => {
    letGoWhenEnded(howl, id, () => {
      // it may have been started anew by then
      layer.id = layer.id === id ? null : layer.id;
    });
    howl.stop(id);
  };
  const isFading = glide(layer, { level: 0, time: LEAVE_MS });
  layer.level = 0;
  if (!isFading) {
    rest();

    return;
  }

  // asked for after the fade, as Howler calls out a fade it cuts short too
  howl.once('fade', rest, id);
}

export function stopReel(reel) {
  if (reel.on) {
    reel.on = false;
    reel.layers.forEach(leave);
  }
}

// Howler forgets its volumes without taking them out of the audio graph, where Safari keeps them
const unplug = ({ _sounds: sounds }) => sounds.forEach(({ _node: node }) => node?.disconnect());

export function unloadReel({ layers }) {
  layers.forEach(({ howl }) => {
    unplug(howl);
    howl.unload();
  });
}
