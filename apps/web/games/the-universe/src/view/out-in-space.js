export const isOutInSpace = ({ adrift, mode }) =>
  mode === 'deep' || Boolean(mode === 'map' && adrift);
