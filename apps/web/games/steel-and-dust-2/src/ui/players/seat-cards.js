import { deviceIcon } from './device-icons.js';
import { describeSeats } from './seat-words.js';

export const seatCard = (root, number) => root.querySelector(`[data-seat="${number}"]`);
export const seatButton = (card) => card.querySelector('.seat-btn');

function drawCard(card, { icon, name, note, button }, { taken, showing }) {
  card.classList.toggle('taken', taken);
  card.classList.toggle('showing', showing);
  card.querySelector('.seat-icon').innerHTML = deviceIcon(icon);
  card.querySelector('.seat-device').textContent = name;
  card.querySelector('.seat-note').textContent = note;
  card.querySelector('.seat-who').hidden = showing;
  card.querySelector('.phone-pair').hidden = !showing;

  seatButton(card).dataset.act = button.act;
  seatButton(card).textContent = button.label;
}

export function drawSeats(root, seats, isTouchScreen) {
  const { showing } = seats;
  const hasPartner = !!seats.partner;
  const { player, partner, count } = describeSeats(seats, isTouchScreen);

  drawCard(seatCard(root, 1), player, { taken: true, showing: showing === 1 });
  drawCard(seatCard(root, 2), partner, { taken: hasPartner, showing: showing === 2 });

  root.querySelector('.seats').classList.toggle('has-code', !!showing);
  root.querySelector('[data-act="shareKeys"]').hidden =
    isTouchScreen || hasPartner || showing === 2;
  root.querySelector('[data-act="join"]').hidden = !isTouchScreen;
  root.querySelector('#playersCount').textContent = count;
}
