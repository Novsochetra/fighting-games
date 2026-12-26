import { bossStrips, sheet } from './enemy-sheet.js';
import { HEAP_SHEETS } from './heap-sheets.js';
import { NEAK_PEAN_SHEETS } from './neak-pean-sheets.js';
import { WADING_BOSS, YEAK_STRIPS } from './wading-sheet.js';

const BOSS = { frameWidth: 192, frameHeight: 112, feetX: 96, feetY: 108 };
// a boss whose own moves reach high (a boulder held overhead) keeps its old frames 48px lower
const TALL_BOSS = { frameWidth: 192, frameHeight: 160, feetX: 96, feetY: 156 };
// a boss whose own moves reach far ahead (a tail laid along the floor) keeps its old frames 32px in
const WIDE_BOSS = { frameWidth: 256, frameHeight: 112, feetX: 128, feetY: 108 };
// a boss whose moves reach both (a sting stabbing ahead, a tail stabbing straight up) gets both
const BIG_BOSS = { frameWidth: 256, frameHeight: 160, feetX: 128, feetY: 156 };
// the Naga Raja's sheet is drawn half as fine again (`density`: sheet pixels per world pixel at
// scale 1, over the usual two), so she stays sharp drawn big
const HUGE_BOSS = { frameWidth: 384, frameHeight: 240, feetX: 192, feetY: 236, density: 1.5 };
// the Kulen Tiger is long rather than tall, drawn as fine as the Naga Raja, with room ahead for the
// paw it strikes out and the pounce it stretches into
const TIGER_BOSS = { frameWidth: 320, frameHeight: 192, feetX: 160, feetY: 186, density: 1.5 };
// the two stone lions stand as wide as they are tall, with room for the leap they stretch into; their
// art is drawn by concepts/stages/sambor-prei-kuk/scripts/sp_lions.py
const LION_BOSS = { frameWidth: 256, frameHeight: 160, feetX: 128, feetY: 154, density: 1.5 };
const LION_STRIPS =
  'idle 4, walk 8, attack 8/3, hurt 4, ko 9, slam 8/5, pounce 12, roar 9, stone 7, dazed 4, dive 6';
// the Boulder Thrower heaves his rock high over his head
const TALL_RAIDER = { frameWidth: 128, frameHeight: 96, feetX: 64, feetY: 92 };
const REACHING_RAIDER = { frameWidth: 160, frameHeight: 96, feetX: 72, feetY: 92 };
// the Pole Raider's pole hangs down under his feet as he goes over on it
const VAULTING_RAIDER = { frameWidth: 176, frameHeight: 128, feetX: 80, feetY: 96 };
// the Shore Man swings a timber as long as he is, and the Rope Hauler his hook over his head
const TIMBER_RAIDER = { frameWidth: 160, frameHeight: 104, feetX: 80, feetY: 100 };
const HOOK_RAIDER = { frameWidth: 128, frameHeight: 112, feetX: 64, feetY: 108 };
// the Crocodile King's sheet too, so his eye, teeth and scale rows survive: long and low
const LONG_BOSS = { frameWidth: 404, frameHeight: 168, feetX: 202, feetY: 162, density: 1.5 };

export const ENEMY_SPRITES = {
  raider: sheet('raider.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  scavenger: sheet('scavenger.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  cutter: sheet('cutter.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, lunge 9/3'),
  jackal: sheet('jackal.png', 'idle 4, walk 8, attack 9/2, hurt 4, ko 9'),
  slinger: sheet('slinger.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  bomber: sheet('bomber.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  sentry: sheet('sentry.png', 'idle 4, walk 8, attack 9/2, hurt 4, ko 9'),
  bulwark: sheet('bulwark.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  juggernaut: sheet('juggernaut.png', 'idle 4, walk 8, attack 9/6, hurt 4, ko 9'),
  witch: sheet('witch.png', 'idle 4, walk 8, attack 9/7, hurt 4, ko 9'),
  scorpion: sheet('scorpion.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  assassin: sheet('assassin.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  vulture: sheet('vulture.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  ox: sheet(
    'ox.png',
    `${bossStrips(5, 5)}, chainHook 9, guardCounter 8/4, execution 12/9`,
    BIG_BOSS,
  ),
  queen: sheet(
    'queen.png',
    `${bossStrips(3, 4)}, burrow 12, emerge 8/4, tailSting 9/4, hiveSwarm 12/8`,
    BIG_BOSS,
  ),
  colossus: sheet(
    'colossus.png',
    'idle 4, walk 8, attack 9/3, hurt 4, ko 9, slam 9/4, charge 8, boulderLob 10/6, spikeLine 8/4, landslide 12/9',
    TALL_BOSS,
  ),
  ghoul: sheet('ghoul.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  hound: sheet('hound.png', 'idle 4, walk 8, attack 9/6, hurt 4, ko 9'),
  monk: sheet('monk.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  spitter: sheet('spitter.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  stoker: sheet('stoker.png', 'idle 4, walk 8, attack 9/2, hurt 4, ko 9'),
  tombguard: sheet('tombguard.png', 'idle 4, walk 8, attack 9/2, hurt 4, ko 9'),
  khan: sheet(
    'khan.png',
    `${bossStrips(5, 4)}, warHorn 8/5, crescentDash 10/4, tempest 12/5`,
    BOSS,
  ),
  // Banteay Srei's raiders recoloured from the raiders whose frames they wear
  lurker: sheet('lurker.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  firepot: sheet('firepot.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
  mantlet: sheet('mantlet.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
  breaker: sheet(
    'breaker.png',
    `${bossStrips(5, 5)}, chainHook 9, guardCounter 8/4, execution 12/9`,
    BIG_BOSS,
  ),
  // the Ash King wears Gravel Khan's frames, burnt to ash, until his own are drawn
  khanAsh: sheet(
    'khan-ash.png',
    `${bossStrips(5, 4)}, warHorn 8/5, crescentDash 10/4, tempest 12/5`,
    BOSS,
  ),
  ironhorn: sheet(
    'ironhorn.png',
    `${bossStrips(6, 5)}, hornRush 10/4, uppercut 8/4, dazed 6, stampede 12/6`,
    TALL_BOSS,
  ),
  cobra: sheet(
    'cobra.png',
    `${bossStrips(5, 5)}, venomSpit 8/3, coilLash 10/6, hypnoticGaze 12/9`,
    WIDE_BOSS,
  ),
  gnoll: sheet(
    'gnoll.png',
    `${bossStrips(6, 4)}, packCall 8, leapingMaul 10/7, bloodFrenzy 12/5`,
    TALL_BOSS,
  ),
  djinn: sheet(
    'djinn.png',
    `${bossStrips(4, 5)}, thunderFist 8/3, dustDevil 8/4, eyeOfStorm 12/6`,
    TALL_BOSS,
  ),
  // greyed for Bokor's moonlit roof, where it stands in for the Lamplighter until his own are drawn
  djinnFog: sheet(
    'djinn-fog.png',
    `${bossStrips(4, 5)}, thunderFist 8/3, dustDevil 8/4, eyeOfStorm 12/6`,
    TALL_BOSS,
  ),
  furnace: sheet(
    'furnace.png',
    `${bossStrips(5, 5)}, fireFlail 10/6, slagPot 8/4, meltdown 10/4`,
    BIG_BOSS,
  ),
  pharaoh: sheet(
    'pharaoh.png',
    `${bossStrips(5, 5)}, mirage 9, scarabCarpet 8/3, curseOfSun 12/9`,
    BIG_BOSS,
  ),
  naga: sheet(
    'naga.png',
    'idle 4, walk 8, attack 9/4, hurt 4, ko 9, slam 9/5, charge 8, tidalCoil 9/5, sevenHeads 8/4, rainbowNaga 12/3',
    HUGE_BOSS,
  ),
  crocKing: sheet(
    'croc-king.png',
    `${bossStrips(5, 5)}, jawsRush 10/4, tailWhip 8/4, dazed 6, deathRoll 12`,
    LONG_BOSS,
  ),
  guardian: sheet(
    'guardian.png',
    `${bossStrips(3, 4)}, stoneGaze 8/4, figRoots 8/3, fourFaces 12/5, crumble 8`,
    BIG_BOSS,
  ),
  yeak: sheet('yeak.png', YEAK_STRIPS, WADING_BOSS),
  vineman: sheet('vineman.png', 'idle 4, walk 8, attack 8/3, hurt 4, ko 9, rope 4'),
  roller: sheet('roller.png', 'idle 4, walk 8, attack 10/8, hurt 4, ko 9', TALL_RAIDER),
  hodman: sheet('hodman.png', 'idle 4, walk 8, attack 7/4, hurt 4, ko 9', TALL_RAIDER),
  shorer: sheet('shorer.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, ram 9/2', TIMBER_RAIDER),
  hauler: sheet('hauler.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, throw 11/3', HOOK_RAIDER),
  macaque: sheet('macaque.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, steal 5'),
  // the river raiders reach out with a spear, a pole and an oar, and hold them high
  diver: sheet('diver.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, hop 2', REACHING_RAIDER),
  poler: sheet(
    'poler.png',
    'idle 4, walk 8, attack 9/4, hurt 4, ko 9, hop 2, vault 10/7',
    VAULTING_RAIDER,
  ),
  oarsman: sheet('oarsman.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, hop 2, chop 9/5', {
    ...REACHING_RAIDER,
    feetX: 68,
  }),
  khla: sheet(
    'khla.png',
    'idle 4, walk 8, attack 8/3, hurt 4, ko 9, slam 8/5, pounce 13, roar 9, charge 8, leap 9, dive 6',
    TIGER_BOSS,
  ),
  singha: sheet('singha.png', LION_STRIPS, LION_BOSS),
  singhaMoss: sheet('singha-moss.png', LION_STRIPS, LION_BOSS),
  ...HEAP_SHEETS,
  ...NEAK_PEAN_SHEETS,
};
