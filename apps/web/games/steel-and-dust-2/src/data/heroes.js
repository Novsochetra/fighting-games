// the hero select's art: the side cards' idle loop and the middle card's; a Shade's are the sword
// row of its own idle and win strips, cut out by tools/pack_hero_strips.py (`cutFrom`), so the menu
// loads one row of each, and the Khmer fighters' are drawn for their cards (tools/hero_cards)
const shadeCards = (folder) => ({
  side: `${folder}card_idle.png`,
  middle: `${folder}card_win.png`,
  cutFrom: { side: 'idle', middle: 'win' },
});
const drawnCards = (folder) => ({
  side: `${folder}card_idle.png`,
  middle: `${folder}card_pose.png`,
});

// the heroes the player can pick, five Shades, two Khmer fighters, Bokator and the Angkor
// Warrior, two street fighters, Break Spin the dancer and Red Storm with his hook on a chain, and
// Thunder Master, an old master with an iron staff; each has its own sprite set and effect colors, a fighting style (data/styles/) and an ultimate
// (data/ultimates/); the Moss, Firefly, Antler Spirit and Blue Shades' ultimate is dressed in their
// element by the same bake as their other strips, so it is drawn from their arsenal too; Bokator
// fights his bare-handed from his own strips, so he has no ultimate strip; `weapon` is the hero's
// own, in hand from the start and never broken: the Shades' sword, Bokator's fists and the Angkor
// Warrior's gold dav, drawn in his sword row as on his card and in his ultimate; `keepsWeapon` marks
// one who takes up no other (a weapon he finds fills his ULT bar), so his strips have one row, and
// `ownWeapon` is what his is called where it is not one of the four, and how it sounds where it
// sounds like none of them; `ownStrips` are the strips only he has, and `frameWidth` the width of his
// frames where a chain or a staff needs more room than the others'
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
    cards: drawnCards('assets/sprites/heroes/bokator/'),
  },
  {
    id: 'angkor',
    name: 'Angkor Warrior',
    tagline: 'Steps out of the Bayon walls',
    weapon: 'sword',
    directory: 'assets/sprites/heroes/angkor/arsenal/',
    ultStrip: 'assets/sprites/heroes/angkor/hero_ult.png',
    ownStrips: ['blade_plant'],
    cards: drawnCards('assets/sprites/heroes/angkor/'),
  },
  {
    id: 'breakspin',
    name: 'Break Spin',
    tagline: 'Owns every corner he spins on',
    weapon: 'fists',
    keepsWeapon: true,
    burstDash: true,
    directory: 'assets/sprites/heroes/breakspin/arsenal/',
    ultStrip: 'assets/sprites/heroes/breakspin/arsenal/hero_ult.png',
    ownStrips: ['side_kick', 'handstand_kick', 'drop_kick'],
    cards: drawnCards('assets/sprites/heroes/breakspin/'),
  },
  {
    id: 'redstorm',
    name: 'Red Storm',
    tagline: 'Nobody walks away from his chain',
    weapon: 'sword',
    keepsWeapon: true,
    ownWeapon: {
      name: 'Hook',
      description: 'A crimson hook on a long chain. It reaches far and pulls them in.',
      icon: 'redstormHook',
    },
    directory: 'assets/sprites/heroes/redstorm/arsenal/',
    ultStrip: 'assets/sprites/heroes/redstorm/arsenal/hero_ult.png',
    ownStrips: ['hook_pull', 'hook_kick', 'red_whirl', 'storm_rise', 'diving_hook', 'storm_shade'],
    frameWidth: 352,
    cards: drawnCards('assets/sprites/heroes/redstorm/'),
  },
  {
    id: 'thundermaster',
    name: 'Thunder Master',
    tagline: 'The storm comes when he lifts his staff',
    weapon: 'sword',
    keepsWeapon: true,
    ownWeapon: {
      name: 'Staff',
      description: 'A long iron staff with silver ends. Heavy, and it hits on both sides.',
      icon: 'thundermasterStaff',
      swing: 'Spear',
      hitSound: 'blunt',
      bladed: false,
    },
    directory: 'assets/sprites/heroes/thundermaster/arsenal/',
    ultStrip: 'assets/sprites/heroes/thundermaster/arsenal/hero_ult.png',
    ownStrips: [
      'thunder_lance',
      'storm_wheel',
      'sky_spin',
      'falling_thunder',
      'staff_whirl',
      'thunder_roll',
      'thunder_shade',
      'iron_stab',
      'hammer_rain',
    ],
    frameWidth: 304,
    cards: drawnCards('assets/sprites/heroes/thundermaster/'),
  },
];

export const DEFAULT_HERO = 'moss';

export function heroById(id) {
  return HEROES.find((hero) => hero.id === id) || HEROES[0];
}
