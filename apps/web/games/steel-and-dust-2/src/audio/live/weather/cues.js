import { randomBetween } from '../../../lib/math.js';
import { cloudFlashAt } from '../../../render/scene/ambient/cloud-flash.js';
import { envelopeGain, oscillator, track } from '../nodes.js';
import { bake } from './bake.js';

const HUSH = 0.05;
const DRIP_SECONDS = [0.5, 2.8];
const ECHOES = [0, 0.19, 0.41, 0.66];
// the light comes first and the sound after it, as from a storm a way off
const THUNDER_SECONDS = [0.6, 1.7];
const THUNDER_LEVEL = 0.24;

// what is heard once, a drip or a roll of thunder, goes through a gate of its own, shut out of play,
// so a roll that has begun stops with the rest in a pause
function openGate({ context, chain }) {
  const gate = context.createGain();
  gate.connect(chain.effectsBus);

  return { gate, isOpen: true };
}

export function gateCues(audio, isOpen) {
  const { weather, context } = audio;
  weather.cues ??= openGate(audio);
  if (weather.cues.isOpen !== isOpen) {
    weather.cues.isOpen = isOpen;
    weather.cues.gate.gain.setTargetAtTime(isOpen ? 1 : 0, context.currentTime, HUSH);
  }

  return weather.cues.gate;
}

// shut and left in its place: what still sounds through it could not end if it were taken away
export function shutCues(audio) {
  if (audio.weather.cues) {
    gateCues(audio, false);
  }
}

export function playDrip(live, { destination, start, level }) {
  const pitch = randomBetween(950, 1900);
  ECHOES.forEach((wait, i) => {
    const envelope = envelopeGain(live, {
      destination,
      start: start + wait,
      attack: 0.003,
      peak: 0.05 * level * Math.pow(0.42, i),
      decay: 0.09 + i * 0.03,
    });
    oscillator(live, {
      wave: 'sine',
      from: pitch,
      to: pitch * 1.35,
      start: start + wait,
      duration: 0.2,
      destination: envelope,
      glide: 0.05,
    });
  });
}

export function dripNow(weather, { cave, now }) {
  if (cave <= 0 || now < weather.nextDrip) {
    return false;
  }

  weather.nextDrip = now + randomBetween(...DRIP_SECONDS) / Math.max(0.3, cave);

  return true;
}

// thunder answers the flash the zone's sky shows (`cloudFlash` of the same `period`)
export const thunderNow = (period, tick) => cloudFlashAt({ period }, tick)?.age === 0;

export function readyThunder({ context, weather }) {
  weather.thunder ??= bake(context, 'thunder');
}

export function playThunder(live, { destination, buffer, start }) {
  const source = track(live, live.context.createBufferSource(), { source: true });
  const volume = track(live, live.context.createGain());
  source.buffer = buffer;
  source.playbackRate.value = randomBetween(0.85, 1.15);
  volume.gain.value = THUNDER_LEVEL * randomBetween(0.6, 1);
  source.connect(volume);
  volume.connect(destination);
  source.start(start + randomBetween(...THUNDER_SECONDS));
}
