const TOLD_FROM_AFAR = ['life', 'sea'];

export const isToldAt = ({ kind, planet }, focus) =>
  planet < 0 || planet === focus || (focus < 0 && TOLD_FROM_AFAR.includes(kind));
