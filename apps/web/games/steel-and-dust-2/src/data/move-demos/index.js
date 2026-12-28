import { heroById } from '../heroes.js';
import { styleOf } from '../styles/index.js';
import { ANGKOR_DEMOS } from './angkor.js';
import { ANTLER_DEMOS } from './antler.js';
import { BLOSSOMRONIN_DEMOS } from './blossomronin.js';
import { BLUETIGER_DEMOS } from './bluetiger.js';
import { BOKATOR_DEMOS } from './bokator.js';
import { BREAKSPIN_DEMOS } from './breakspin.js';
import { EMBER_DEMOS } from './ember.js';
import { FIREFLY_DEMOS } from './firefly.js';
import { MOSS_DEMOS } from './moss.js';
import { NIGHTVIPER_DEMOS } from './nightviper.js';
import { REDSTORM_DEMOS } from './redstorm.js';
import { THUNDERMASTER_DEMOS } from './thundermaster.js';
import { ultimateDemo } from './ultimate.js';

const DEMOS = {
  moss: MOSS_DEMOS,
  firefly: FIREFLY_DEMOS,
  antler: ANTLER_DEMOS,
  ember: EMBER_DEMOS,
  bokator: BOKATOR_DEMOS,
  angkor: ANGKOR_DEMOS,
  breakspin: BREAKSPIN_DEMOS,
  redstorm: REDSTORM_DEMOS,
  thundermaster: THUNDERMASTER_DEMOS,
  bluetiger: BLUETIGER_DEMOS,
  nightviper: NIGHTVIPER_DEMOS,
  blossomronin: BLOSSOMRONIN_DEMOS,
};

// every hero's own techniques answer to the same keys
const TECHNIQUE_STEPS = {
  S1: ['K1', 'S1'],
  S2: ['K1', 'K2', 'S2'],
  S3: ['K1', 'K2', 'K3', 'S3'],
  AS: ['jump', 'AK', 'AS'],
};

export const DEMO_HEROES = Object.keys(DEMOS).map(heroById);

export const hasDemos = (heroId) => Boolean(DEMOS[heroId]);

export const demoHeroFor = (heroId) => (hasDemos(heroId) ? heroId : DEMO_HEROES[0].id);

function techniqueDemos(heroId) {
  const { techniques } = styleOf(heroId);

  return Object.entries(TECHNIQUE_STEPS).map(([id, steps]) => ({
    id,
    kind: 'special',
    name: techniques[id].name,
    steps,
    ...DEMOS[heroId].techniques[id],
  }));
}

export function demosOf(heroId) {
  const { combos, ultimate } = DEMOS[heroId];

  return [
    ...combos.map((combo) => ({ ...combo, kind: 'combo' })),
    ...techniqueDemos(heroId),
    { ...ultimateDemo(heroId), kind: 'ultimate', tip: ultimate },
  ];
}

export const tunedDemo = (heroId, demo) => ({ ...demo, ...DEMOS[heroId].tuned?.[demo.id] });

export const pickDemo = (demos, id) => demos.find((demo) => demo.id === id) ?? demos[0];
