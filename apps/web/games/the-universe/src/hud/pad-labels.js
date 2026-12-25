export const padLabels = (situation) => ({
  rise: situation === 'walk' ? 'Jump' : 'Up',
  sink: situation === 'swim' ? 'Dive' : 'Down',
  fly: situation === 'fly' ? 'Walk' : 'Fly',
});
