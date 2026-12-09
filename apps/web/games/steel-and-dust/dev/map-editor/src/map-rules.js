import { itemsOf } from '../../../../../packages/map/src/map-layers.js';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../../src/config.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { ROAD_PROP_KEYS } from '../../../src/data/missions/map-spec.js';

const AMBUSHES = ['drop', 'burrow'];

const unknownKinds = (kinds, where) =>
  kinds.filter((kind) => !ENEMY_TYPES[kind]).map((kind) => `${where} sends a ${kind}, no raider`);

function waveProblems(wave, where) {
  if (!Array.isArray(wave?.kinds) || wave.kinds.length === 0) {
    return [`${where} has no raiders`];
  }

  const unknownAmbush = 'ambush' in wave && !AMBUSHES.includes(wave.ambush);
  const ambushProblems = unknownAmbush ? [`${where} has no such ambush`] : [];

  return [...unknownKinds(wave.kinds, where), ...ambushProblems];
}

function fightProblems(zone, where) {
  const screens = zone.width / VIEW_WIDTH;
  const wholeScreens = Number.isInteger(screens) && screens >= 1;
  const widthProblems = wholeScreens ? [] : [`${where} is not whole screens`];

  const waves = zone.props?.waves;
  if (!Array.isArray(waves) || waves.length === 0) {
    return [...widthProblems, `${where} has no waves`];
  }

  const wavesProblems = waves.flatMap((wave, i) => waveProblems(wave, `${where} wave ${i + 1}`));

  return [...widthProblems, ...wavesProblems];
}

function bossProblems(zone, where) {
  const oneScreen = zone.width === VIEW_WIDTH;
  const screenProblems = oneScreen ? [] : [`${where} is a boss's, one screen wide`];

  const isBoss = ENEMY_TYPES[zone.props.boss]?.boss;
  const bossKindProblems = isBoss ? [] : [`${where} has no boss ${zone.props.boss}`];

  return [...screenProblems, ...bossKindProblems];
}

function zoneProblems(map) {
  const zones = itemsOf(map, 'zones');
  const roadProblems = zones.length === 0 ? ['the road has no zones'] : [];

  return zones.reduce((problems, zone, i) => {
    const where = `zone ${i + 1}`;
    const previous = zones[i - 1];
    const overlaps = previous && zone.x < previous.x + previous.width;
    const overlapProblems = overlaps ? [`${where} overlaps zone ${i}`] : [];

    const ownProblems = zone.props?.boss ? bossProblems(zone, where) : fightProblems(zone, where);

    return [...problems, ...overlapProblems, ...ownProblems];
  }, roadProblems);
}

const PROP_FIELDS = {
  platform: ['width', 'rise', 'material'],
  conveyor: ['segments', 'direction'],
};

function propProblems(map) {
  return itemsOf(map, 'props').flatMap((item) =>
    (PROP_FIELDS[item.kind] ?? [])
      .filter((field) => item.props?.[field] === undefined)
      .map((field) => `the ${item.kind} at ${item.x} has no ${field}`),
  );
}

function propertyProblems({ properties = {} }) {
  const doors = [properties.endWall, properties.entry].filter((door) => door !== undefined);
  const problems = doors.filter((door) => !PROP_SPRITES[door]).map((door) => `no door ${door}`);
  if (!PAINTED_THEMES[properties.theme]) {
    problems.push(`no theme ${properties.theme}`);
  }

  return [...problems, ...unknownKinds(properties.reinforcements ?? [], 'the horn')];
}

export const MAP_RULES = {
  id: 'steel-and-dust',
  layers: {
    zones: { type: 'regions', kinds: ['zone'] },
    ground: { type: 'ground' },
    water: { type: 'regions', kinds: ['moat'] },
    props: { type: 'objects', kinds: ['platform', 'conveyor', ...Object.keys(ROAD_PROP_KEYS)] },
  },
  problems: (map) => [...propertyProblems(map), ...zoneProblems(map), ...propProblems(map)],
};
