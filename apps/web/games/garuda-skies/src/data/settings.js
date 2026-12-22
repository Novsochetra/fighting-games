export const SETTINGS_KEY = 'garuda-skies:settings';

export const DEFAULT_SETTINGS = {
  effects: 0.8,
  music: 0.6,
  invert: false,
  steering: 'normal',
  rumble: true,
  quality: 'auto',
  shake: true,
  name: null,
  look: 0,
  map: 0,
  level: 1,
  bots: 3,
  view: 0,
  taught: false,
};

export const STEERING = { soft: 0.75, normal: 1, sharp: 1.35 };

const share = (label) => (settings, by) => {
  const value = Math.round((settings[label] + by * 0.2) * 5) / 5;

  return { [label]: Math.min(1, Math.max(0, value)) };
};

const flip = (label) => (settings) => ({ [label]: !settings[label] });

const cycle = (label, values) => (settings, by) => {
  const next = values.indexOf(settings[label]) + by;

  return { [label]: values[(next + values.length) % values.length] };
};

const onOff = (label) => (settings) => (settings[label] ? 'On' : 'Off');
const percent = (label) => (settings) => `${Math.round(settings[label] * 100)}%`;
const named = (label, names) => (settings) => names[settings[label]];

export const SETTING_TABS = [
  {
    name: 'Sound',
    rows: [
      { id: 'effects', label: 'Sounds', show: percent('effects'), step: share('effects') },
      { id: 'music', label: 'Music', show: percent('music'), step: share('music') },
    ],
  },
  {
    name: 'Flying',
    rows: [
      {
        id: 'steering',
        label: 'Steering',
        show: named('steering', { soft: 'Soft', normal: 'Normal', sharp: 'Sharp' }),
        step: cycle('steering', ['soft', 'normal', 'sharp']),
      },
      { id: 'invert', label: 'Pull down to climb', show: onOff('invert'), step: flip('invert') },
      { id: 'rumble', label: 'Vibration', show: onOff('rumble'), step: flip('rumble') },
    ],
  },
  {
    name: 'Picture',
    rows: [
      {
        id: 'quality',
        label: 'Detail',
        show: named('quality', { auto: 'Automatic', sharp: 'Always sharp', fast: 'Always fast' }),
        step: cycle('quality', ['auto', 'sharp', 'fast']),
      },
      { id: 'shake', label: 'Screen shake', show: onOff('shake'), step: flip('shake') },
    ],
  },
];
