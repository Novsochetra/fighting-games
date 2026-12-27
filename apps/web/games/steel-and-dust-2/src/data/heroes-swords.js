import { drawnCards } from './heroes-fighters.js';

// the heroes who keep to swords of their own, laid out as HEROES's: Night Viper, a street fighter with
// two short ones, and Blossom Ronin with his very long one
export const SWORD_HEROES = [
  {
    id: 'nightviper',
    name: 'Night Viper',
    tagline: 'Two swords, and you see neither coming',
    weapon: 'sword',
    keepsWeapon: true,
    ownWeapon: {
      name: 'Twin Swords',
      shortName: 'Twins',
      description: 'Two short swords that never rest. Close and very fast, violet in the dark.',
      icon: 'nightviperSwords',
    },
    directory: 'assets/sprites/heroes/nightviper/arsenal/',
    ultStrip: 'assets/sprites/heroes/nightviper/arsenal/hero_ult.png',
    ownStrips: [
      'violet_arrow',
      'viper_ring',
      'violet_rise',
      'fang_drop',
      'cross_cuts',
      'moon_cut',
      'twin_lunge',
      'blade_dance',
      'blade_air',
    ],
    frameWidth: 288,
    cards: drawnCards('assets/sprites/heroes/nightviper/'),
  },
  {
    id: 'blossomronin',
    name: 'Blossom Ronin',
    tagline: 'When the petals fall, it is already over',
    weapon: 'sword',
    keepsWeapon: true,
    ownWeapon: {
      name: 'Nodachi',
      shortName: 'Blade',
      description: 'A sword as long as he is tall. Its cuts are wide, and they reach far.',
      icon: 'blossomroninSword',
    },
    directory: 'assets/sprites/heroes/blossomronin/arsenal/',
    ultStrip: 'assets/sprites/heroes/blossomronin/arsenal/hero_ult.png',
    ownStrips: [
      'moon_slide',
      'petal_ring',
      'rising_blossom',
      'falling_petal',
      'twin_moons',
      'turning_cut',
      'low_moon',
      'running_cut',
      'white_moon',
      'blossom_drop',
    ],
    frameWidth: 272,
    footRoom: 32,
    cards: drawnCards('assets/sprites/heroes/blossomronin/'),
  },
];
