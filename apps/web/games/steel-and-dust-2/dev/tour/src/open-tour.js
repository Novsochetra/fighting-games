import { whenGameReady } from './game-frame.js';

await whenGameReady(document.getElementById('game'));

// this page runs the game's modules too, and Chrome drops requests when both ask for all of them at
// once, so they are loaded here only once the game has its own
await import('./main.js');
