# Prop sprites

The pieces set on a painted road, one PNG per kind in `src/data/prop-sprites.js`, drawn at half
scale like the fighters; `feetX`, `feetY` is the pixel set on the road.

Every road ends at a door in `doors/` (`src/data/door-sprites.js`): a building
seen three-quarters on from the left, steps rising from the road to a black doorway in its left
wall, which faces them and stands open, and its long wall turning away to the right with no door in
it. The hero climbs the steps and runs straight into the doorway, fading into the dark, and
the next road starts on the same building turned round (`<name>-out.png`), which the hero comes out
of and down. Each door's `opening` marks its doorway in its pixels, its sill on the porch, and
`steps` the columns its steps climb, from the road to the porch; measure them again when a door is
redrawn. The last road's door has no turned-round twin, as no road comes after it.
