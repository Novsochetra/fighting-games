import { hintShown } from '../overlays/hint-place.js';
import { goBox } from './alerts.js';
import { nameBox } from './banner-place.js';
import { callBox } from './boss-call.js';
import { bossNameBox } from './boss-words.js';
import { comboBox } from './combo.js';

const BOXES = [(game) => hintShown(game)?.box, callBox, comboBox, nameBox, bossNameBox, goBox];

// what of the HUD hangs into the sky over the fight on this tick, on the screen: words and bars keep off it
export const platesShown = (game) => BOXES.map((boxOf) => boxOf(game)).filter(Boolean);
