const [mode, ...rest] = process.argv.slice(2);

export { mode };

export const flag = (name, fallback) => {
  const at = rest.indexOf(`--${name}`);
  if (at < 0) {
    return fallback;
  }

  const next = rest[at + 1];

  return next === undefined || next.startsWith('--') ? true : next;
};
