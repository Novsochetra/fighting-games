import { whenGameReady } from '../../tour/src/game-frame.js';

const ready = await whenGameReady(document.getElementById('game'));

// this page runs the game's modules too, and Chrome drops requests when both ask for all of them at
// once, so they are loaded here only once the game has its own
const { createScan } = await import('./scan-road.js');

window.__sceneScan = createScan(ready);
