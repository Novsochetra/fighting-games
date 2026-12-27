import { releaseWhenEnded } from '../one-shot.js';
import { bake } from './bake.js';

// how loud each loop is heard for the zone's weather: light rain is single drops, and the sheet of
// rain comes in under them as it thickens
const GAINS = {
  patter: ({ rain }) => 0.075 * Math.sqrt(rain),
  downpour: ({ rain }) => 0.1 * rain * rain,
  stream: ({ water }) => 0.09 * water,
  hum: ({ cave }) => 0.1 * cave,
  gusts: ({ wind }) => 0.12 * wind,
  frogs: ({ frogs }) => 0.09 * frogs,
  insects: ({ insects }) => 0.05 * insects,
  breeze: ({ dryWind, gust = 0 }) => 0.07 * dryWind * (1 + 1.6 * gust),
};

const LOOP_NAMES = Object.keys(GAINS);
const PLACED = 0.7;
const EASE = 0.45;
// a pause cuts the weather off as fast as it can go without a click
const HUSH = 0.05;
const HEARD = 0.001;

function startSide(context, { buffer, volume, side }) {
  const source = context.createBufferSource();
  source.buffer = buffer;
  source.loop = true;

  const nodes = [source];
  if (context.createStereoPanner) {
    const panner = context.createStereoPanner();
    panner.pan.value = side * PLACED;
    nodes.push(panner);
  }

  nodes.forEach((node, i) => node.connect(nodes[i + 1] ?? volume));
  source.start(0, side > 0 ? buffer.duration / 2 : 0);

  return { source, nodes };
}

// one loop heard from both sides, the second half a turn behind, so it stands wide round the player
// and its two ends never come together
function startVoice({ context, chain }, name) {
  const buffer = bake(context, name);
  const volume = context.createGain();
  volume.gain.value = 0;
  volume.connect(chain.effectsBus);
  const sides = [-1, 1].map((side) => startSide(context, { buffer, volume, side }));

  return { volume, sides, level: 0 };
}

export function steer(voice, { level, now }) {
  if (Math.abs(level - voice.level) < HEARD && (level > 0 || voice.level === 0)) {
    return;
  }

  voice.level = level;
  voice.volume.gain.setTargetAtTime(level, now, level > 0 ? EASE : HUSH);
}

const isNeeded = (name, levels) => GAINS[name](levels) > 0;

export function startNext(audio, voices, most) {
  const name = LOOP_NAMES.find((loop) => !voices[loop] && isNeeded(loop, most));
  if (name) {
    voices[name] = startVoice(audio, name);
  }

  return Boolean(name);
}

export function steerVoices(voices, levels, now) {
  for (const [name, voice] of Object.entries(voices)) {
    steer(voice, { level: GAINS[name](levels), now });
  }
}

export function stopVoices(voices) {
  for (const { sides, volume } of Object.values(voices)) {
    const sources = sides.map(({ source }) => source);
    releaseWhenEnded({ nodes: [...sides.flatMap(({ nodes }) => nodes), volume], sources });
    sources.forEach((source) => source.stop());
  }
}
