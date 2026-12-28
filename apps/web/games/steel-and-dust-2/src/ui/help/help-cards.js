import { TIPS } from '../../data/help-tips.js';
import { foeFace } from './help-faces.js';
import { buttonWords } from './key-label.js';

const TWO_PLAYERS = [
  {
    title: 'Join in',
    text: 'After Play, on Who plays?: scan the code with a phone, press START on a gamepad, or share the keyboard.',
  },
  {
    title: 'One keyboard',
    text: 'Player 2 runs with ← →, jumps with ↑ or Enter, attacks with , . / and dashes with right Shift.',
  },
  { title: 'Shared lives', text: 'A fallen hero gets straight back up while a life is left.' },
];

function cardHtml({ title, text, foe }) {
  const face = foe === undefined ? '' : foeFace(foe);

  return `<li>${face}<span><b>${title}</b>${text}</span></li>`;
}

const cardsHtml = (cards) => `<ul class="scroll help-notes">${cards.map(cardHtml).join('')}</ul>`;

export const twoPlayersHtml = () => cardsHtml(TWO_PLAYERS);

export const tipsHtml = (tab, device) =>
  cardsHtml(TIPS[tab].map((tip) => ({ ...tip, text: buttonWords(tip.text, device) })));
