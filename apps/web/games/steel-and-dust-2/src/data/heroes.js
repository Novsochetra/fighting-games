import { drawnCards, FIGHTER_HEROES } from './heroes-fighters.js';
import { SWORD_HEROES } from './heroes-swords.js';

// the hero select's art: the side cards' idle loop and the middle card's; a Shade's are the sword
// row of its own idle and win strips, cut out by tools/pack_hero_strips.py (`cutFrom`), so the menu
// loads one row of each, and the Khmer fighters' are drawn for their cards (tools/hero_cards)
const shadeCards = (folder) => ({
  side: `${folder}card_idle.png`,
  middle: `${folder}card_win.png`,
  cutFrom: { side: 'idle', middle: 'win' },
});

// the heroes the player can pick, five Shades, two Khmer fighters, Bokator and the Angkor Warrior, and
// the fighters of heroes-fighters.js and heroes-swords.js; each has its own sprite set and effect
// colors, a fighting style (data/styles/) and an ultimate (data/ultimates/); the Moss, Firefly,
// Antler Spirit and Blue Shades' ultimate is dressed in their element by the same bake as their
// other strips, so it is drawn from their arsenal too; Bokator fights his bare-handed from his own
// strips, so he has no ultimate strip; `weapon` is the hero's
// own, in hand from the start and never broken: the Shades' sword, Bokator's fists and the Angkor
// Warrior's gold dav; `keepsWeapon` marks
// one who takes up no other (a weapon he finds fills his ULT bar), so his strips have one row, and
// `ownWeapon` is what his is called where it is not one of the four, and how it sounds where it
// sounds like none of them, its `shortName` what the weapon box has room for; `ownStrips` are the
// strips only he has, `frameWidth` the width of his frames where a chain or a staff needs more room
// than the others', and `footRoom` the px under his feet where his blade sweeps lower than them
export const HEROES = [
  {
    id: 'moss',
    name: 'Moss Shade',
    tagline: 'Patient blade of the old grove',
    weapon: 'sword',
    directory: 'assets/sprites/hero/arsenal/',
    ultStrip: 'assets/sprites/hero/arsenal/hero_ult.png',
    cards: shadeCards('assets/sprites/hero/'),
  },
  {
    id: 'firefly',
    name: 'Firefly Shade',
    tagline: 'Fights in a swarm of sparks',
    weapon: 'sword',
    directory: 'assets/sprites/heroes/firefly/arsenal/',
    ultStrip: 'assets/sprites/heroes/firefly/arsenal/hero_ult.png',
    cards: shadeCards('assets/sprites/heroes/firefly/'),
  },
  {
    id: 'antler',
    name: 'Antler Spirit Shade',
    tagline: 'Horned ghost of the dunes',
    weapon: 'sword',
    directory: 'assets/sprites/heroes/antler/arsenal/',
    ultStrip: 'assets/sprites/heroes/antler/arsenal/hero_ult.png',
    cards: shadeCards('assets/sprites/heroes/antler/'),
  },
  {
    id: 'blue',
    name: 'Blue Shade',
    tagline: 'Cold steel, no shadow',
    weapon: 'sword',
    directory: 'assets/sprites/heroes/blue/arsenal/',
    ultStrip: 'assets/sprites/heroes/blue/arsenal/hero_ult.png',
    cards: shadeCards('assets/sprites/heroes/blue/'),
  },
  {
    id: 'ember',
    name: 'Ember Shade',
    tagline: 'Walked out of the burning woods',
    weapon: 'sword',
    directory: 'assets/sprites/heroes/ember/arsenal/',
    ultStrip: 'assets/sprites/heroes/ember/hero_ult.png',
    cards: shadeCards('assets/sprites/heroes/ember/'),
  },
  {
    id: 'bokator',
    name: 'Bokator',
    tagline: 'Pounds the lion, as Angkor taught',
    weapon: 'fists',
    directory: 'assets/sprites/heroes/bokator/arsenal/',
    ultStrip: null,
    ownStrips: [
      'straight_fist',
      'shin_kick',
      'body_knee',
      'back_kick',
      'flying_knee',
      'head_kick',
      'tornado_kick',
      'flying_fist',
      'fist_rush',
      'rising_fist',
      'sky_kick',
      'dash_knee',
      'floor_sweep',
      'air_knee',
      'air_fist',
      'air_kick',
      'heel_drop',
    ],
    cards: drawnCards('assets/sprites/heroes/bokator/'),
  },
  {
    id: 'angkor',
    name: 'Angkor Warrior',
    tagline: 'One gold blade, a thousand cuts',
    weapon: 'sword',
    keepsWeapon: true,
    ownWeapon: {
      name: 'Gold Dav',
      shortName: 'Dav',
      description: 'A long gold sword held in both hands. Long reach, pale light behind every cut.',
      icon: 'angkorDav',
    },
    directory: 'assets/sprites/heroes/angkor/arsenal/',
    ultStrip: 'assets/sprites/heroes/angkor/arsenal/hero_ult.png',
    ownStrips: [
      'low_sweep',
      'dav_whirl',
      'dav_line',
      'dav_storm',
      'dav_needles',
      'dav_rush',
      'dav_wheel',
      'dav_roll',
    ],
    frameWidth: 272,
    footRoom: 12,
    cards: drawnCards('assets/sprites/heroes/angkor/'),
  },
  ...FIGHTER_HEROES,
  ...SWORD_HEROES,
];

export const DEFAULT_HERO = 'moss';

export function heroById(id) {
  return HEROES.find((hero) => hero.id === id) || HEROES[0];
}
