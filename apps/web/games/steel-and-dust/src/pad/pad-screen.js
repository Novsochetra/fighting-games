import { phoneStatusWords } from './pad-words.js';

// a pad runs no fight, so its stage says how it is linked instead: on a handheld skin, the
// handheld's own screen. The stage takes every touch as play (gesture guards), which leaves its
// Menu no click, so a lifted finger opens the pad's menu
export function installPadScreen({ document, padMode, act }) {
  document.body.classList.add('pad-mode');
  document.getElementById('padScreen').hidden = false;
  document.getElementById('padMenuBtn').addEventListener('pointerup', () => act('padMenu'));

  for (const button of document.querySelectorAll('[data-pad-seat]')) {
    button.addEventListener('click', () => padMode.beSeat(Number(button.dataset.padSeat)));
  }

  const said = ['padScreenStatus', 'padMenuStatus'].map((id) => document.getElementById(id));
  const again = document.getElementById('padAgain');
  padMode.listen((state) => {
    for (const node of said) {
      node.textContent = phoneStatusWords(state);
      Object.assign(node.dataset, { status: state.status, way: state.way });
    }

    again.hidden = state.status !== 'closed';
  });
}
