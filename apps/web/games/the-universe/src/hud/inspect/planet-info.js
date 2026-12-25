import { STAGES } from '../../sim/life.js';
import { degrees, spanWords } from '../measures.js';

const COLDEST = 60;
const HOTTEST = 760;
const BOILS = 450;
const DRY = -5;

const share = (value) => Math.min(1, Math.max(0, value));
const percent = (value) => `${Math.round(share(value) * 100)}%`;
const hasSea = ({ sea, T: heat }) => sea > DRY && heat < BOILS;

const LOOKS = [
  [({ kind }) => kind === 'gas', 'Gas giant'],
  [({ magma }) => magma > 0.2, 'World of lava'],
  [({ ice }) => ice > 0.7, 'World of ice'],
  [({ green }) => green > 0.2, 'Green world'],
  [(planet) => hasSea(planet) && planet.oceanShare > 0.8, 'World of water'],
  [hasSea, 'World with seas'],
  [({ press }) => press < 0.01, 'Bare rock'],
  [() => true, 'Desert world'],
];

const STORIES = [
  'Nothing lives here yet.',
  'Tiny life swims here, too small to see.',
  'Tiny life makes the first oxygen here.',
  'Simple plants grow here.',
  'Animals live here.',
];

function groundFacts(planet) {
  const { T: heat, press, oceanShare, stage } = planet;
  const ocean = hasSea(planet) ? oceanShare : 0;

  return [
    { name: 'Heat', value: degrees(heat), share: share((heat - COLDEST) / (HOTTEST - COLDEST)) },
    { name: 'Ocean', value: percent(ocean), share: share(ocean) },
    { name: 'Air', value: press < 0.01 ? 'Almost none' : `${press.toFixed(2)} bar` },
    { name: 'Life', value: STAGES[stage] },
  ];
}

function speciesFacts({ plantKinds, animalKinds }) {
  return [
    { name: 'Plant species', value: String(plantKinds) },
    { name: 'Animal species', value: String(animalKinds) },
  ].filter(({ value }) => Number(value) > 0);
}

const giantFacts = (moons) => [
  { name: 'Moons', value: String(moons) },
  { name: 'Ground', value: 'None to land on' },
];

export function planetInfo(planet, { host, moons }) {
  const isGiant = planet.kind === 'gas';
  const look = LOOKS.find(([fits]) => fits(planet))[1];

  return {
    title: planet.name,
    kind: host ? `${look}, moon of ${host.name}` : look,
    story: isGiant ? 'A ball of deep cloud.' : STORIES[planet.stage],
    facts: [
      ...(isGiant ? giantFacts(moons) : groundFacts(planet)),
      { name: 'Weight', value: `${planet.mass.toFixed(2)} × Earth` },
      { name: 'Pull', value: `${planet.g.toFixed(2)} × Earth` },
      { name: 'Age', value: spanWords(planet.age) },
      ...speciesFacts(planet),
    ],
  };
}
