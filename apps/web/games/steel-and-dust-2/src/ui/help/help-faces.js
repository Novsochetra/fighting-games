export const heroFace = ({ cards }, className = '') =>
  `<span class="help-face ${className}" style="background-image: url(${cards.side})" aria-hidden="true"></span>`;

export const foeFace = (place) =>
  `<span class="help-foe" style="--foe: ${place}" aria-hidden="true"></span>`;
