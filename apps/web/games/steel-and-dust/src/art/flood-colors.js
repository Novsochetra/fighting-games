// how the flood looks in each zone, by its scene (fx/water-<look>, drawn by pd_water.py from the
// same colours): `deep`, what lies under its painted rows, its darkest silt, and `mirror` (0 to 1),
// how much of what stands over it is seen in it
export const FLOOD_LOOKS = {
  fields: { deep: '#4c493c', mirror: 0.32 },
  canal: { deep: '#1e231b', mirror: 0.58 },
  village: { deep: '#1c2221', mirror: 0.66 },
  cut: { deep: '#281919', mirror: 0.5 },
  cave: { deep: '#101215', mirror: 0.5 },
  terraces: { deep: '#2c372e', mirror: 0.55 },
  court: { deep: '#3a2a26', mirror: 0.62 },
};
