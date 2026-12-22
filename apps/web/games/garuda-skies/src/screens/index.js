import { code } from './code.js';
import { hangar } from './hangar.js';
import { help } from './help.js';
import { joining } from './joining.js';
import { lobby } from './lobby.js';
import { map } from './map.js';
import { mode } from './mode.js';
import { online } from './online.js';
import { pause } from './pause.js';
import { results } from './results.js';
import { settings } from './settings.js';
import { title } from './title.js';

// In the air there are no buttons to draw: the flight draws its own dials.
const flight = { focus: null, backdrop: 'flight', draw: () => {} };

export const SCREENS = {
  title,
  mode,
  map,
  hangar,
  online,
  code,
  joining,
  lobby,
  settings,
  help,
  pause,
  results,
  flight,
};
