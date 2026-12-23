const OPEN = 18000;
// how far the top is closed: a pause and a fall sound from behind a door, an ultimate holds the
// world's breath, and a hero near his end hears less and less
const TONES = { away: 520, ultimate: 800, danger: 2400, clear: OPEN };
const DIP = 0.68;
const DIP_EASE = 0.012;
const LIFT_EASE = 0.14;
const TONE_EASE = 0.09;

const dialOf = (param, value) => {
  param.value = value;

  return { param, value };
};

function turn(dial, { value, now, ease }) {
  if (dial.value === value) {
    return;
  }

  dial.value = value;
  dial.param.setTargetAtTime(value, now, ease);
}

export function openDesk(audio) {
  const { context, chain } = audio;
  const bus = context.createGain();
  const tone = context.createBiquadFilter();
  tone.type = 'lowpass';
  bus.connect(tone);
  tone.connect(chain.musicBus);

  return {
    bus,
    nodes: [bus, tone],
    level: dialOf(bus.gain, 1),
    tone: dialOf(tone.frequency, OPEN),
  };
}

export function closeDesk(desk) {
  desk?.nodes.forEach((node) => node.disconnect());
}

export function steerDesk(desk, { tone, isStruck, now }) {
  turn(desk.tone, { value: TONES[tone], now, ease: TONE_EASE });
  // a heavy blow pushes the music down for a moment, so the blow itself stands out
  turn(desk.level, { value: isStruck ? DIP : 1, now, ease: isStruck ? DIP_EASE : LIFT_EASE });
}
