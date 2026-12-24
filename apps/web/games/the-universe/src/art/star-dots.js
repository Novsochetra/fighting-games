const DOTS = {
  giant: '#a9c4ff',
  hyper: '#7fa6ff',
  red: '#ff6a3c',
  pulsar: '#9fdcff',
  hole: '#ff9a4a',
  dwarf: '#ff8a5c',
  orange: '#ffb070',
};

export const GALAXY_DOT = '#b9c6ff';
export const dotOf = (kind) => DOTS[kind] ?? '#ffe2a8';
